/**
 * api.js
 * Cliente de las funciones del servidor. El navegador nunca ve claves ni prompts.
 *
 *   POST /api/chat    respuesta del modelo, si hay proveedor configurado
 *   GET  /api/agenda  horarios disponibles
 *   POST /api/agenda  crear la reserva
 *
 * Si una función no está desplegada o no está configurada, se devuelve
 * { disponible:false } y el asistente continúa con su flujo guiado.
 */

const TIEMPO_LIMITE = 15000;

async function pedir(url, opciones = {}) {
  const control = new AbortController();
  const reloj = setTimeout(() => control.abort(), TIEMPO_LIMITE);
  try {
    const r = await fetch(url, Object.assign({ signal: control.signal, credentials: "omit" }, opciones));
    if (r.status === 404 || r.status === 501) return { disponible: false, motivo: "no_configurado" };
    if (r.status === 429) return { disponible: false, motivo: "limite" };
    if (!r.ok) return { disponible: false, motivo: "error_servidor" };
    const datos = await r.json();
    return Object.assign({ disponible: true }, datos);
  } catch (e) {
    return { disponible: false, motivo: e.name === "AbortError" ? "tiempo" : "red" };
  } finally {
    clearTimeout(reloj);
  }
}

/** Consulta libre al modelo. `mensajes` son turnos {rol, texto} ya sanitizados. */
export function preguntar(mensajes, contexto) {
  return pedir("/api/chat", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ mensajes, contexto })
  });
}

/** Horarios disponibles. Devuelve { disponible, horarios:[{inicio, etiqueta}] }. */
export function horarios(modalidad) {
  const q = modalidad ? "?modalidad=" + encodeURIComponent(modalidad) : "";
  return pedir("/api/agenda" + q, { method: "GET" });
}

/** Crea la reserva. Solo se anuncia como confirmada si responde { reservado:true }. */
export function reservar(datos) {
  return pedir("/api/agenda", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(datos)
  });
}
