/**
 * conocimiento.js
 * Carga la base aprobada y busca la entrada más pertinente.
 * Es la misma base que usa el servidor para el contexto del modelo, de modo que
 * el asistente responde igual con IA configurada o sin ella.
 */

let base = null;
let cargando = null;

export async function cargar() {
  if (base) return base;
  if (cargando) return cargando;
  cargando = fetch("/assistant/knowledge.json", { credentials: "omit" })
    .then((r) => (r.ok ? r.json() : null))
    .then((d) => { base = d && Array.isArray(d.entradas) ? d : { entradas: [] }; return base; })
    .catch(() => { base = { entradas: [] }; return base; });
  return cargando;
}

function normalizar(t) {
  return String(t).toLowerCase()
    .normalize("NFD").replace(/[\u0300-\u036f]/g, "")
    .replace(/[^a-z0-9ñ\s]/g, " ")
    .replace(/\s+/g, " ").trim();
}

/**
 * Devuelve la entrada con mayor coincidencia, o null si ninguna supera el umbral.
 * Puntúa por clave encontrada, dando más peso a las claves largas y específicas.
 */
export function buscar(consulta, minimo = 2) {
  if (!base || !base.entradas.length) return null;
  const texto = " " + normalizar(consulta) + " ";
  let mejor = null;
  let mejorPuntaje = 0;

  for (const entrada of base.entradas) {
    let puntaje = 0;
    for (const clave of entrada.claves) {
      const c = normalizar(clave);
      if (!c) continue;
      if (texto.includes(" " + c + " ") || texto.includes(" " + c)) {
        puntaje += c.includes(" ") ? 3 : (c.length > 6 ? 2 : 1);
      }
    }
    if (puntaje > mejorPuntaje) { mejorPuntaje = puntaje; mejor = entrada; }
  }
  return mejorPuntaje >= minimo ? mejor : null;
}

/** Contexto que se envía al servidor cuando la capa de IA está activa. */
export function contextoPara(consulta, cantidad = 3) {
  if (!base) return [];
  const texto = " " + normalizar(consulta) + " ";
  return base.entradas
    .map((e) => {
      let p = 0;
      for (const clave of e.claves) {
        const c = normalizar(clave);
        if (c && texto.includes(c)) p += c.includes(" ") ? 3 : 1;
      }
      return { e, p };
    })
    .filter((x) => x.p > 0)
    .sort((a, b) => b.p - a.p)
    .slice(0, cantidad)
    .map((x) => ({ tema: x.e.tema, respuesta: x.e.respuesta, enlace: x.e.enlace || "" }));
}
