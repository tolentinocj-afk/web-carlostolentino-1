/**
 * privacidad.js
 * Minimización de datos, consentimiento y conservación temporal.
 * Nada se guarda ni se transmite antes de que la persona acepte.
 */

const CLAVE = "sol-conversacion";
const VIDA_MS = 2 * 60 * 60 * 1000; // 2 horas: la conversación no sobrevive a la jornada

/** Patrones de datos que este chat no debe recibir jamás. */
const SENSIBLES = [
  { re: /\bclave\s*sol\b/i,                              tipo: "clave SOL" },
  { re: /\b(contrase[nñ]a|password|clave de acceso)\b/i, tipo: "contraseña" },
  { re: /\b(?:\d[ -]?){13,19}\b/,                        tipo: "número de tarjeta" },
  { re: /\bcvv\b|\bcvc\b/i,                              tipo: "código de tarjeta" },
  { re: /\b(clave|token|codigo|código)\s*(de\s*)?(banca|bancaria|digital)\b/i, tipo: "clave bancaria" },
  { re: /\bcuenta\s*(bancaria|interbancaria|cci)\b[^.]{0,20}\d{8,}/i, tipo: "cuenta bancaria" }
];

/** Detecta datos sensibles en un texto. Devuelve el tipo detectado o null. */
export function detectarSensible(texto) {
  for (const s of SENSIBLES) if (s.re.test(texto)) return s.tipo;
  return null;
}

/** Enmascara secuencias largas de dígitos antes de exponer un texto fuera del chat. */
export function enmascarar(texto) {
  return String(texto).replace(/\b(?:\d[ -]?){9,}\b/g, (m) => {
    const d = m.replace(/\D/g, "");
    return d.length > 4 ? "*".repeat(d.length - 4) + d.slice(-4) : m;
  });
}

/**
 * Redacta un texto que ya se detectó como sensible: borra el valor que sigue a la palabra
 * clave y cualquier secuencia de cuatro dígitos o más. Se aplica al eco en pantalla y al
 * historial, de modo que el dato no queda ni a la vista ni guardado en el navegador.
 */
export function redactar(texto) {
  return String(texto)
    .replace(/\b(clave|contrase(?:\u00f1|n)a|password|pin|cvv|cvc|token)\b(\s+(?:sol|bancaria|digital|de\s+banca))?\s*(?:es|son|:|=)?\s*[^\s,.;]{3,}/gi,
      (m, p1, p2) => p1 + (p2 || "") + ": \u2022\u2022\u2022\u2022")
    .replace(/\b\d(?:[ -]?\d){3,}\b/g, "\u2022\u2022\u2022\u2022");
}

/** Recorta y limpia lo que escribe el visitante antes de usarlo en cualquier lado. */
export function sanitizarEntrada(texto, max = 1200) {
  return String(texto)
    .replace(/[\u0000-\u001f\u007f]/g, " ")
    .replace(/\s+/g, " ")
    .trim()
    .slice(0, max);
}

/** Escapa HTML. Todo lo que venga del visitante o del servidor pasa por aquí. */
export function escaparHTML(texto) {
  return String(texto)
    .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;").replace(/'/g, "&#39;");
}

/* ---------- conservación temporal ---------- */

let consentimiento = false;

export function darConsentimiento() { consentimiento = true; }
export function hayConsentimiento() { return consentimiento; }

/**
 * Guarda el estado de la conversación para que sobreviva a la navegación entre páginas.
 * Solo sessionStorage: se borra al cerrar la pestaña y nunca sale del dispositivo.
 * window.SOL_PERSISTENCIA permite desactivarlo por completo.
 */
export function guardarEstado(estado) {
  if (!window.SOL_PERSISTENCIA) return;
  try {
    sessionStorage.setItem(CLAVE, JSON.stringify({ t: Date.now(), estado }));
  } catch (e) { /* modo privado o almacenamiento bloqueado: se continúa sin persistencia */ }
}

export function leerEstado() {
  if (!window.SOL_PERSISTENCIA) return null;
  try {
    const crudo = sessionStorage.getItem(CLAVE);
    if (!crudo) return null;
    const guardado = JSON.parse(crudo);
    if (!guardado || !guardado.t || Date.now() - guardado.t > VIDA_MS) { borrarEstado(); return null; }
    return guardado.estado;
  } catch (e) { return null; }
}

export function borrarEstado() {
  try { sessionStorage.removeItem(CLAVE); } catch (e) {}
  consentimiento = false;
}

/** Aviso que se muestra antes de pedir cualquier dato de contacto. */
export const AVISO_DATOS =
  "Antes de seguir: los datos que me des se usan solo para responder tu consulta y coordinar la " +
  "reunión, conforme a la Ley 29733 y a la política de privacidad. Puedes pedirme que los elimine " +
  "cuando quieras. No me compartas contraseñas, clave SOL ni datos bancarios.";
