/**
 * /api/chat
 * Puente con el proveedor de IA. La clave vive solo aquí, en variables de entorno.
 *
 * Variables:
 *   AI_PROVIDER   "anthropic" | "openai"        (si falta, la función responde 501)
 *   AI_API_KEY    clave del proveedor
 *   AI_MODEL      identificador del modelo (opcional, hay uno por defecto por proveedor)
 *
 * Si no hay proveedor configurado devuelve 501 y el asistente sigue con su guion propio.
 * Nunca registra el contenido de las conversaciones.
 */

import { SYSTEM_PROMPT, bloqueContexto } from "./_prompt.js";

const LIMITE_VENTANA_MS = 60 * 1000;
const LIMITE_PETICIONES = 8;      // por IP y por minuto
const MAX_CARACTERES = 1200;
const MAX_TURNOS = 8;

const visitas = new Map();        // memoria del contenedor: suficiente como primera barrera

function limitar(ip) {
  const ahora = Date.now();
  const registro = visitas.get(ip) || { desde: ahora, n: 0 };
  if (ahora - registro.desde > LIMITE_VENTANA_MS) { registro.desde = ahora; registro.n = 0; }
  registro.n++;
  visitas.set(ip, registro);
  if (visitas.size > 2000) visitas.clear();
  return registro.n <= LIMITE_PETICIONES;
}

function limpiar(texto) {
  return String(texto || "")
    .replace(/[\u0000-\u001f\u007f]/g, " ")
    .replace(/\s+/g, " ")
    .trim()
    .slice(0, MAX_CARACTERES);
}

export default async function handler(req, res) {
  res.setHeader("Cache-Control", "no-store");

  if (req.method !== "POST") {
    return res.status(405).json({ error: "metodo_no_permitido" });
  }

  const proveedor = process.env.AI_PROVIDER;
  const clave = process.env.AI_API_KEY;
  if (!proveedor || !clave) {
    // Sin configurar: el cliente cae a su flujo guiado. No es un error del visitante.
    return res.status(501).json({ error: "no_configurado" });
  }

  const ip = (req.headers["x-forwarded-for"] || "").split(",")[0].trim() || "anonimo";
  if (!limitar(ip)) {
    return res.status(429).json({ error: "demasiadas_peticiones" });
  }

  let cuerpo = req.body;
  if (typeof cuerpo === "string") { try { cuerpo = JSON.parse(cuerpo); } catch (e) { cuerpo = {}; } }

  const turnos = Array.isArray(cuerpo && cuerpo.mensajes) ? cuerpo.mensajes.slice(-MAX_TURNOS) : [];
  if (!turnos.length) return res.status(400).json({ error: "sin_mensajes" });

  const mensajes = turnos
    .map((t) => ({
      role: t && t.rol === "asistente" ? "assistant" : "user",
      content: limpiar(t && t.texto)
    }))
    .filter((m) => m.content);

  if (!mensajes.length) return res.status(400).json({ error: "sin_mensajes" });

  const contexto = bloqueContexto(cuerpo && cuerpo.contexto);
  const ultimo = mensajes[mensajes.length - 1];
  ultimo.content = contexto + "\n\nMensaje del visitante:\n" + ultimo.content;

  try {
    const respuesta = proveedor === "openai"
      ? await conOpenAI(clave, mensajes)
      : await conAnthropic(clave, mensajes);

    if (!respuesta) return res.status(502).json({ error: "sin_respuesta" });
    return res.status(200).json({ respuesta });
  } catch (e) {
    // Se registra el tipo de fallo, nunca el contenido de la conversación.
    console.error("[api/chat] fallo del proveedor:", e && e.name);
    return res.status(502).json({ error: "proveedor_no_disponible" });
  }
}

async function conAnthropic(clave, mensajes) {
  const r = await fetch("https://api.anthropic.com/v1/messages", {
    method: "POST",
    headers: {
      "content-type": "application/json",
      "x-api-key": clave,
      "anthropic-version": "2023-06-01"
    },
    body: JSON.stringify({
      model: process.env.AI_MODEL || "claude-sonnet-4-5",
      max_tokens: 400,
      temperature: 0.4,
      system: SYSTEM_PROMPT,
      messages: mensajes
    })
  });
  if (!r.ok) throw new Error("http_" + r.status);
  const d = await r.json();
  const bloque = Array.isArray(d.content) ? d.content.find((c) => c.type === "text") : null;
  return bloque ? bloque.text.trim() : null;
}

async function conOpenAI(clave, mensajes) {
  const r = await fetch("https://api.openai.com/v1/chat/completions", {
    method: "POST",
    headers: { "content-type": "application/json", authorization: "Bearer " + clave },
    body: JSON.stringify({
      model: process.env.AI_MODEL || "gpt-4o-mini",
      max_tokens: 400,
      temperature: 0.4,
      messages: [{ role: "system", content: SYSTEM_PROMPT }].concat(mensajes)
    })
  });
  if (!r.ok) throw new Error("http_" + r.status);
  const d = await r.json();
  const m = d.choices && d.choices[0] && d.choices[0].message;
  return m && m.content ? m.content.trim() : null;
}
