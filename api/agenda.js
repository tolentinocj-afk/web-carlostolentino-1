/**
 * /api/agenda
 * Capa de integración con el sistema de reservas.
 *
 *   GET   devuelve los horarios disponibles
 *   POST  crea la reserva
 *
 * Variables:
 *   BOOKING_PROVIDER   "calcom"  (único implementado por ahora)
 *   CALCOM_API_KEY     clave de API de Cal.com
 *   CALCOM_EVENT_TYPE  id numérico del tipo de evento
 *   BOOKING_URL        enlace público de reserva, usado como respaldo y para reprogramar
 *
 * Sin configuración devuelve 501 y el asistente ofrece WhatsApp. Nunca inventa horarios
 * ni confirma reservas que el proveedor no haya confirmado.
 */

const ZONA = "America/Lima";
const DIAS_VISTA = 10;

function noConfigurado(res) {
  res.setHeader("Cache-Control", "no-store");
  return res.status(501).json({ error: "agenda_no_configurada", enlacePublico: process.env.BOOKING_URL || null });
}

function etiquetaLima(iso) {
  const f = new Date(iso);
  const dia = f.toLocaleDateString("es-PE", {
    weekday: "long", day: "numeric", month: "long", timeZone: ZONA
  });
  const hora = f.toLocaleTimeString("es-PE", {
    hour: "2-digit", minute: "2-digit", hour12: true, timeZone: ZONA
  });
  return dia.charAt(0).toUpperCase() + dia.slice(1) + ", " + hora;
}

export default async function handler(req, res) {
  res.setHeader("Cache-Control", "no-store");

  const proveedor = process.env.BOOKING_PROVIDER;
  const clave = process.env.CALCOM_API_KEY;
  const tipoEvento = process.env.CALCOM_EVENT_TYPE;

  if (proveedor !== "calcom" || !clave || !tipoEvento) return noConfigurado(res);

  try {
    if (req.method === "GET") return await listar(req, res, clave, tipoEvento);
    if (req.method === "POST") return await crear(req, res, clave, tipoEvento);
    return res.status(405).json({ error: "metodo_no_permitido" });
  } catch (e) {
    console.error("[api/agenda] fallo:", e && e.name);
    return res.status(502).json({ error: "agenda_no_disponible" });
  }
}

async function listar(req, res, clave, tipoEvento) {
  const desde = new Date();
  const hasta = new Date(Date.now() + DIAS_VISTA * 24 * 60 * 60 * 1000);

  const url = "https://api.cal.com/v1/slots?apiKey=" + encodeURIComponent(clave) +
    "&eventTypeId=" + encodeURIComponent(tipoEvento) +
    "&startTime=" + encodeURIComponent(desde.toISOString()) +
    "&endTime=" + encodeURIComponent(hasta.toISOString()) +
    "&timeZone=" + encodeURIComponent(ZONA);

  const r = await fetch(url);
  if (!r.ok) throw new Error("http_" + r.status);
  const d = await r.json();

  const bruto = d && d.slots ? d.slots : {};
  const horarios = [];
  Object.keys(bruto).sort().forEach((dia) => {
    (bruto[dia] || []).forEach((s) => {
      const inicio = s.time || s.start;
      if (inicio) horarios.push({ inicio, etiqueta: etiquetaLima(inicio) });
    });
  });

  return res.status(200).json({
    zona: ZONA,
    horarios: horarios.slice(0, 6),
    enlacePublico: process.env.BOOKING_URL || null
  });
}

async function crear(req, res, clave, tipoEvento) {
  let cuerpo = req.body;
  if (typeof cuerpo === "string") { try { cuerpo = JSON.parse(cuerpo); } catch (e) { cuerpo = {}; } }

  const inicio = String((cuerpo && cuerpo.inicio) || "").slice(0, 40);
  const nombre = String((cuerpo && cuerpo.nombre) || "").trim().slice(0, 80);
  const contacto = String((cuerpo && cuerpo.contacto) || "").trim().slice(0, 120);
  if (!inicio || !nombre || !contacto) return res.status(400).json({ error: "datos_incompletos" });

  const esCorreo = contacto.includes("@");
  const payload = {
    eventTypeId: Number(tipoEvento),
    start: inicio,
    timeZone: ZONA,
    language: "es",
    metadata: {
      origen: "sol-web",
      modalidad: String((cuerpo && cuerpo.modalidad) || "").slice(0, 20),
      area: String((cuerpo && cuerpo.area) || "").slice(0, 60)
    },
    responses: {
      name: nombre,
      // Cal.com exige un correo. Cuando la persona solo dejó teléfono se marca el caso
      // para que el estudio lo contacte por WhatsApp con el número indicado.
      email: esCorreo ? contacto : "sin-correo@carlostolentino.pe",
      notes: (esCorreo ? "" : "Contacto por WhatsApp: " + contacto + ". ") +
             String((cuerpo && cuerpo.resumen) || "").slice(0, 500)
    }
  };

  const r = await fetch("https://api.cal.com/v1/bookings?apiKey=" + encodeURIComponent(clave), {
    method: "POST",
    headers: { "content-type": "application/json" },
    body: JSON.stringify(payload)
  });

  if (!r.ok) {
    // No se anuncia como reservada ninguna cita que el proveedor no haya confirmado.
    return res.status(502).json({ reservado: false, error: "no_confirmado" });
  }

  const d = await r.json();
  const reserva = d && (d.booking || d);
  const uid = reserva && reserva.uid;

  return res.status(200).json({
    reservado: true,
    etiqueta: etiquetaLima(inicio),
    enlaceGestion: uid ? "https://cal.com/booking/" + uid : (process.env.BOOKING_URL || null)
  });
}
