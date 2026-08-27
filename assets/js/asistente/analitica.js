/**
 * analitica.js
 * Eventos del embudo comercial y técnicos. Nunca el contenido de la conversación.
 *
 * Embudo: chat_abierto -> consulta_iniciada -> caso_calificado -> agenda_iniciada -> reunion_confirmada
 *
 * Salida: window.dataLayer si existe (GTM), y un CustomEvent "sol:evento" en document para
 * que cualquier otra herramienta pueda escuchar sin acoplarse a este módulo.
 */

const PERMITIDOS = new Set([
  "chat_abierto",
  "chat_cerrado",
  "consulta_iniciada",
  "area_identificada",
  "caso_calificado",
  "escalamiento_humano",
  "agenda_iniciada",
  "reunion_confirmada",
  "conversacion_abandonada",
  "error_tecnico"
]);

/** Campos que pueden acompañar a un evento. Cualquier otro se descarta. */
const CAMPOS = new Set(["area", "urgencia", "canal", "motivo", "paso", "detalle"]);

function limpiar(datos) {
  const salida = {};
  Object.keys(datos || {}).forEach((k) => {
    if (!CAMPOS.has(k)) return;
    const v = datos[k];
    if (typeof v === "string") salida[k] = v.slice(0, 60);
    else if (typeof v === "number" || typeof v === "boolean") salida[k] = v;
  });
  return salida;
}

export function evento(nombre, datos) {
  if (!PERMITIDOS.has(nombre)) return;
  const carga = Object.assign({ evento: nombre }, limpiar(datos));

  try {
    if (Array.isArray(window.dataLayer)) window.dataLayer.push(Object.assign({ event: "sol_" + nombre }, carga));
  } catch (e) { /* la analítica nunca debe romper el chat */ }

  try {
    document.dispatchEvent(new CustomEvent("sol:evento", { detail: carga }));
  } catch (e) {}
}

/** Marca el abandono si la persona se va con una conversación calificada sin agendar. */
export function vigilarAbandono(obtenerEstado) {
  window.addEventListener("pagehide", () => {
    const e = obtenerEstado();
    if (e && e.calificado && !e.reservado) {
      evento("conversacion_abandonada", { paso: e.paso, area: e.area });
    }
  }, { once: true });
}
