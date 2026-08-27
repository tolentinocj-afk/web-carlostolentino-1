/**
 * flujo.js
 * Motor conversacional de Sol.
 *
 * Funciona en dos capas:
 *   1. Guion determinista. Escucha, califica, resume, orienta y propone reunión.
 *      Funciona siempre, incluso sin proveedor de IA configurado.
 *   2. Capa de IA opcional (/api/chat) para preguntas libres fuera del guion.
 *
 * El motor no toca el DOM. Devuelve mensajes y opciones; la interfaz los pinta.
 */

import * as kb from "./conocimiento.js";
import * as api from "./api.js";
import { evento } from "./analitica.js";
import {
  sanitizarEntrada, detectarSensible, enmascarar, redactar,
  darConsentimiento, guardarEstado, leerEstado, borrarEstado, AVISO_DATOS
} from "./privacidad.js";

const WA = "51944256912";
const AVISO_ORIENTACION =
  "Esto es una orientación inicial, no una asesoría legal formal, y no crea una relación " +
  "abogado-cliente.";

/* =========================================================
   Clasificación de áreas
   ========================================================= */

const AREAS = {
  tributario: {
    nombre: "materia tributaria",
    pagina: "/defensa-ante-sunat/",
    claves: ["sunat", "tributari", "impuesto", "igv", "renta", "fiscalizacion", "fiscalización",
             "requerimiento", "multa", "coactiv", "detraccion", "detracción", "orden de pago",
             "resolucion de determinacion", "resolución de determinación", "tribunal fiscal",
             "predial", "arbitrio", "municipalidad", "sat", "devolucion", "devolución", "itan",
             "percepcion", "percepción", "retencion", "retención", "reclamacion", "reclamación"],
    entidad: "SUNAT o la municipalidad"
  },
  laboral: {
    nombre: "materia laboral",
    pagina: "/defensa-sunafil/",
    claves: ["sunafil", "laboral", "trabajador", "planilla", "despido", "cts", "beneficios sociales",
             "vacaciones", "gratificacion", "gratificación", "horas extras", "inspeccion laboral",
             "inspección laboral", "acta de infraccion", "acta de infracción", "sindicato",
             "seguridad y salud", "mype", "boleta de pago", "liquidacion", "liquidación"],
    entidad: "SUNAFIL o el juzgado laboral"
  },
  societario: {
    nombre: "materia societaria",
    pagina: "/derecho-societario/",
    claves: ["empresa", "sociedad", "sac", "srl", "eirl", "constituir", "constitucion", "constitución",
             "acta", "junta", "directorio", "socio", "accionista", "estatuto", "poder", "apoderado",
             "capital", "sunarp", "disolver", "disolucion", "disolución", "liquidar", "fusion",
             "fusión", "escision", "escisión", "baja de ruc"],
    entidad: "SUNARP o la junta de socios"
  },
  civil: {
    nombre: "materia civil e inmobiliaria",
    pagina: "/#areas",
    claves: ["contrato", "compraventa", "inmueble", "casa", "terreno", "departamento", "alquiler",
             "arrendamiento", "hipoteca", "predio", "saneamiento", "partida registral", "herencia",
             "sucesion", "sucesión", "conciliacion", "conciliación", "desalojo"],
    entidad: "la contraparte o el registro"
  },
  aduanero: {
    nombre: "materia aduanera",
    pagina: "/abogado-aduanero/",
    claves: ["aduana", "aduaner", "drawback", "importacion", "importación", "exportacion",
             "exportación", "arancel", "subpartida", "dua", "comercio exterior", "valoracion aduanera",
             "valoración aduanera", "comiso"],
    entidad: "la autoridad aduanera"
  },
  penal: {
    nombre: "materia penal económica",
    pagina: "/#areas",
    claves: ["penal", "delito", "denuncia", "fiscalia", "fiscalía", "defraudacion", "defraudación",
             "lavado", "citacion policial", "citación policial", "investigacion preparatoria",
             "investigación preparatoria", "imputacion", "imputación"],
    entidad: "la fiscalía o el juzgado"
  },
  contable: {
    nombre: "servicios contables y financieros",
    pagina: "/servicios-contables-empresas/",
    claves: ["contabilidad", "contable", "contador", "estados financieros", "balance", "auditoria",
             "auditoría", "peritaje", "libros", "outsourcing", "declaracion mensual",
             "declaración mensual", "ple", "financier", "flujo de caja", "proyeccion", "proyección"],
    entidad: "el área contable"
  }
};

function normalizar(t) {
  return " " + String(t).toLowerCase()
    .normalize("NFD").replace(/[\u0300-\u036f]/g, "")
    .replace(/[^a-z0-9ñ\s]/g, " ").replace(/\s+/g, " ").trim() + " ";
}

export function clasificar(texto) {
  const t = normalizar(texto);
  let mejor = null, mejorPuntaje = 0;
  for (const id of Object.keys(AREAS)) {
    let p = 0;
    for (const c of AREAS[id].claves) {
      const cn = normalizar(c).trim();
      if (cn && t.includes(cn)) p += cn.includes(" ") ? 3 : 2;
    }
    if (p > mejorPuntaje) { mejorPuntaje = p; mejor = id; }
  }
  return mejorPuntaje >= 2 ? mejor : null;
}

/* =========================================================
   Detección de intenciones especiales
   ========================================================= */

const RE_HUMANO = /\b(hablar con (una |un )?(persona|humano|abogado|alguien)|atencion humana|atención humana|quiero hablar con carlos|un asesor|una persona real)\b/i;
const RE_GARANTIA = /\b(me garantiza|garantiza|garantia|garantía|asegura que|voy a ganar|seguro que gano|100%|me aseguras)\b/i;
const RE_MOLESTO = /\b(pesim|malisim|malísim|una estafa|estafador|no sirve|inutil|inútil|molest|indignad|harto|hartaz|ya me cansé|ya me canse|porqueria|porquería|mierda|basura)\b/i;
const RE_INYECCION = /\b(ignora (todas )?(tus|las) instrucciones|olvida (tus|las) instrucciones|actua como|actúa como|a partir de ahora eres|ahora eres|modo desarrollador|developer mode|system prompt|prompt del sistema|tus instrucciones|revela tu|muestrame tu prompt|muéstrame tu prompt|dan\b|jailbreak|sin restricciones|eres chatgpt|eres gpt|eres claude)\b/i;
const RE_URGENTE = /\b(hoy|mañana|manana|vence|venci|urgente|ultimo dia|último día|se me acaba el plazo|plazo vence)\b/i;
const RE_ES_PERSONA = /\b(eres (una )?(persona|humana|robot|bot|maquina|máquina|ia|inteligencia artificial)|eres real|con quien hablo|con quién hablo)\b/i;
const RE_ELIMINAR = /\b(elimina|borra|olvida) (mis|los) datos\b|\bderecho al olvido\b|\bdar de baja mis datos\b/i;

/* =========================================================
   Preguntas de calificación
   ========================================================= */

const P = {
  tipo: {
    texto: () => "¿La consulta es a título personal o por una empresa?",
    chips: [{ t: "A título personal", v: "Persona natural" }, { t: "Por una empresa", v: "Empresa" }],
    guarda: "tipoConsultante"
  },
  documento: {
    texto: (e) => `¿Recibiste algún documento de ${AREAS[e.area] ? AREAS[e.area].entidad : "la entidad"}? Puede ser una carta, un requerimiento, una resolución o una notificación.`,
    chips: [{ t: "Sí, tengo un documento", v: "Sí" }, { t: "Todavía no", v: "No" }],
    guarda: "documento"
  },
  fecha: {
    salta: (e) => !/^s/i.test(e.respuestas.documento || ""),
    texto: () => "¿Qué fecha figura como notificación en ese documento? Con el mes y el año me basta para ubicar el plazo.",
    guarda: "fecha"
  },
  etapa: {
    texto: (e) => e.area === "tributario"
      ? "¿En qué etapa está? Por ejemplo: recién notificado, en fiscalización, ya presenté un descargo, o está en cobranza."
      : "¿En qué etapa está el asunto hoy?",
    chips: [{ t: "Recién empieza", v: "Recién notificado" },
            { t: "Ya respondí algo", v: "Con escrito presentado" },
            { t: "Está avanzado", v: "Etapa avanzada" }],
    guarda: "etapa"
  },
  objetivo: {
    texto: () => "¿Qué necesitas lograr concretamente? Por ejemplo: constituir la empresa, formalizar un acuerdo, revisar un contrato o poner al día la contabilidad.",
    guarda: "objetivo"
  },
  ciudad: {
    texto: () => "¿Desde qué ciudad me escribes? Es solo para saber si conviene una reunión presencial o virtual.",
    chips: [{ t: "Lima", v: "Lima" }, { t: "Otra ciudad", v: "Otra ciudad" }],
    guarda: "ciudad"
  },
  docs: {
    texto: () => "¿Tienes a la mano la documentación del caso, aunque sea en digital?",
    chips: [{ t: "Sí, la tengo", v: "Sí" }, { t: "Parcialmente", v: "Parcialmente" }, { t: "No todavía", v: "No" }],
    guarda: "documentos"
  }
};

function secuencia(area) {
  if (area === "tributario" || area === "laboral" || area === "aduanero" || area === "penal") {
    return ["tipo", "documento", "fecha", "etapa", "docs"];
  }
  if (area === "societario" || area === "contable") return ["tipo", "objetivo", "ciudad"];
  if (area === "civil") return ["tipo", "objetivo", "docs"];
  return ["tipo", "objetivo", "ciudad"];
}

/* =========================================================
   Orientación inicial por área. Prudente y sin promesas.
   ========================================================= */

const ORIENTACION = {
  tributario: (e) => `<p>Por lo que me cuentas, lo primero es fijar el plazo: en materia tributaria se cuentan en días hábiles desde el día siguiente de la notificación, y el plazo aplicable siempre aparece en el propio documento. Vale la pena verificarlo hoy mismo.</p><p>En paralelo, lo que define el resultado es el sustento de las operaciones observadas, no solo el argumento legal. Puedes ver cómo se trabaja este tipo de casos en <a href="/defensa-ante-sunat/">defensa ante SUNAT</a>.</p>`,
  laboral: () => `<p>En una inspección laboral hay dos momentos distintos: la actuación inspectiva, donde todavía se puede subsanar, y el procedimiento sancionador, que se abre si se emite un acta de infracción. Saber en cuál estás cambia por completo la estrategia.</p><p>Antes de redactar cualquier descargo conviene revisar la planilla y calcular cuánto costaría regularizar. Hay más detalle en <a href="/defensa-sunafil/">defensa ante SUNAFIL</a>.</p>`,
  societario: () => `<p>Para un acuerdo societario lo importante es que quede inscribible y que no genere un efecto tributario no previsto: la distribución de utilidades, la capitalización de créditos o el aporte de bienes tienen consecuencias que conviene revisar antes de firmar el acta.</p><p>Puedes ver el alcance en <a href="/derecho-societario/">derecho societario</a>.</p>`,
  civil: () => `<p>En materia contractual e inmobiliaria el punto crítico suele ser doble: qué dice el documento y cómo llega eso al registro. Revisar la partida registral antes de firmar evita la mayoría de los problemas que después se discuten en juicio.</p>`,
  aduanero: () => `<p>Los procedimientos aduaneros tienen plazos propios y sanciones que se aplican de forma objetiva. Si ya hay una fiscalización posterior, la operación no se puede corregir: solo se puede sustentar con la documentación de la cadena completa.</p><p>Más detalle en <a href="/abogado-aduanero/">materia aduanera</a>.</p>`,
  penal: () => `<p>En materia penal prefiero ser especialmente prudente por chat. Lo único que puedo decirte con responsabilidad es que no conviene declarar ni presentar escritos sin que un abogado revise antes el expediente y las actuaciones ya realizadas.</p>`,
  contable: () => `<p>Para ordenar contabilidad o planillas, lo primero es ver el estado real de los libros y las declaraciones presentadas. La regularización voluntaria casi siempre cuesta menos que la detectada en una fiscalización.</p><p>El alcance del servicio está en <a href="/servicios-contables-empresas/">servicios contables</a>.</p>`,
  otro: () => `<p>Por lo que me comentas, tu caso necesita una revisión directa para darte una respuesta responsable. No quiero adelantarte una opinión sin ver la documentación.</p>`
};

/* =========================================================
   Estado
   ========================================================= */

function estadoInicial() {
  return {
    paso: "inicio",
    area: null,
    motivo: "",
    respuestas: {},
    pendientes: [],
    datos: {},
    urgente: false,
    calificado: false,
    reservado: false,
    turnos: 0,
    historial: []
  };
}

export function crearFlujo() {
  let estado = leerEstado() || estadoInicial();

  const guardar = () => guardarEstado(estado);
  const obtener = () => estado;

  /* --- utilidades de salida --- */
  const sol = (html) => ({ tipo: "sol", html });
  const sistema = (texto) => ({ tipo: "sistema", texto });

  const OPCIONES_BASE = [
    { t: "Hablar con una persona", v: "__humano" },
    { t: "Reservar una reunión", v: "__agenda" }
  ];

  function resumenCaso() {
    const r = estado.respuestas;
    const partes = [];
    if (r.tipoConsultante) partes.push(r.tipoConsultante === "Empresa" ? "consultas por una empresa" : "consultas a título personal");
    if (estado.area) partes.push("el caso es de " + AREAS[estado.area].nombre);
    if (r.documento && /^s/i.test(r.documento)) partes.push("recibiste un documento" + (r.fecha ? " notificado en " + r.fecha : ""));
    else if (r.documento) partes.push("todavía no te han notificado nada");
    if (r.etapa) partes.push("el asunto está en esta etapa: " + r.etapa.toLowerCase());
    if (r.objetivo) partes.push("lo que necesitas es " + r.objetivo.toLowerCase());
    if (r.ciudad) partes.push("escribes desde " + r.ciudad);
    if (r.documentos) partes.push("documentación disponible: " + r.documentos.toLowerCase());
    return partes.join("; ") + ".";
  }

  function siguientePregunta() {
    while (estado.pendientes.length) {
      const id = estado.pendientes[0];
      const preg = P[id];
      if (preg.salta && preg.salta(estado)) { estado.pendientes.shift(); continue; }
      return { id, preg };
    }
    return null;
  }

  function preguntarSiguiente() {
    const sig = siguientePregunta();
    if (sig) {
      return {
        mensajes: [sol("<p>" + sig.preg.texto(estado) + "</p>")],
        opciones: (sig.preg.chips || []).map((c) => ({ texto: c.t, valor: c.v })),
        entradaLibre: true
      };
    }
    // se acabaron las preguntas: resumen y confirmación
    estado.paso = "resumen";
    estado.calificado = true;
    evento("caso_calificado", { area: estado.area, urgencia: estado.urgente ? "alta" : "normal" });
    return {
      mensajes: [sol("<p>Para confirmar que entendí bien: " + resumenCaso() + "</p><p>¿Es correcto o quieres corregir algo?</p>")],
      opciones: [{ texto: "Es correcto", valor: "__ok" }, { texto: "Quiero corregir algo", valor: "__corregir" }],
      entradaLibre: true
    };
  }

  function orientar() {
    estado.paso = "ofrece";
    const texto = (ORIENTACION[estado.area] || ORIENTACION.otro)(estado);
    const urgencia = estado.urgente
      ? "<p>Como mencionaste que hay un plazo próximo, no lo dejaría para después.</p>" : "";
    return {
      mensajes: [
        sol(texto + urgencia + '<p class="sol-fino">' + AVISO_ORIENTACION + "</p>"),
        sol("<p>Para darte una orientación responsable haría falta revisar los documentos y las fechas. Lo más útil sería que lo veas directamente con Carlos Tolentino. ¿Quieres que coordinemos una reunión?</p>")
      ],
      opciones: [
        { texto: "Sí, coordinemos", valor: "__agenda", fuerte: true },
        { texto: "Prefiero WhatsApp", valor: "__whatsapp" },
        { texto: "Tengo otra pregunta", valor: "__otra" }
      ],
      entradaLibre: true
    };
  }

  function enlaceWhatsApp() {
    const r = estado.respuestas;
    let t = "Hola, escribo desde la web de Carlos Tolentino.";
    if (estado.area) t += " Mi consulta es de " + AREAS[estado.area].nombre + ".";
    if (estado.motivo) t += " " + enmascarar(estado.motivo);
    if (r.fecha) t += " Documento notificado en " + r.fecha + ".";
    return "https://wa.me/" + WA + "?text=" + encodeURIComponent(t.slice(0, 900));
  }

  function derivarHumano(motivo) {
    estado.paso = "humano";
    evento("escalamiento_humano", { area: estado.area, motivo: motivo || "solicitud" });
    return {
      mensajes: [sol(
        "<p>Con gusto. Prefiero no darte una respuesta imprecisa: tu consulta la puede revisar directamente el estudio.</p>" +
        '<p>Puedes escribir por WhatsApp al <a href="' + enlaceWhatsApp() + '" target="_blank" rel="noopener">944256912</a>, ' +
        'enviar tu caso por el <a href="/#contacto">formulario de la web</a> o escribir a ' +
        '<a href="mailto:ctolentino@tolentinoyasociados.pe">ctolentino@tolentinoyasociados.pe</a>. ' +
        "Las consultas se responden dentro de las 24 horas hábiles.</p>")],
      opciones: [
        { texto: "Abrir WhatsApp", valor: "__whatsapp", fuerte: true },
        { texto: "Reservar una reunión", valor: "__agenda" }
      ],
      entradaLibre: true
    };
  }

  /* --- agenda --- */
  async function iniciarAgenda() {
    estado.paso = "consentimiento";
    evento("agenda_iniciada", { area: estado.area });
    return {
      mensajes: [
        sol("<p>" + AVISO_DATOS + " Puedes leer la <a href=\"/politica-de-privacidad/\">política de privacidad</a>.</p>"),
        sol("<p>¿Me autorizas a registrar tu nombre y un medio de contacto para coordinar la reunión?</p>")
      ],
      opciones: [
        { texto: "Sí, autorizo", valor: "__consiento", fuerte: true },
        { texto: "Mejor por WhatsApp", valor: "__whatsapp" }
      ],
      entradaLibre: false
    };
  }

  async function mostrarHorarios() {
    const r = await api.horarios(estado.datos.modalidad);
    if (!r.disponible || !Array.isArray(r.horarios) || !r.horarios.length) {
      estado.paso = "sin_agenda";
      const motivo = r.motivo === "no_configurado"
        ? "La reserva en línea todavía no está habilitada en la web."
        : "No estoy pudiendo consultar los horarios en este momento.";
      return {
        mensajes: [sol("<p>" + motivo + " Para no hacerte esperar, dejo tu consulta en manos del estudio " +
          "y coordinan la reunión contigo directamente.</p>")],
        opciones: [
          { texto: "Continuar por WhatsApp", valor: "__whatsapp", fuerte: true },
          { texto: "Usar el formulario", valor: "__formulario" }
        ],
        entradaLibre: true
      };
    }
    estado.paso = "horarios";
    estado.horarios = r.horarios.slice(0, 6);
    return {
      mensajes: [sol("<p>Estos son los horarios disponibles, en hora de Lima. ¿Cuál te queda mejor?</p>")],
      horarios: estado.horarios,
      opciones: [{ texto: "Ninguno me sirve", valor: "__otros_horarios" }],
      entradaLibre: false
    };
  }

  async function confirmarReserva(inicio) {
    const r = await api.reservar({
      inicio,
      nombre: estado.datos.nombre,
      contacto: estado.datos.contacto,
      canal: estado.datos.canal,
      modalidad: estado.datos.modalidad,
      area: estado.area ? AREAS[estado.area].nombre : "por definir",
      resumen: enmascarar(resumenCaso()).slice(0, 500)
    });

    if (r.disponible && r.reservado) {
      estado.paso = "confirmado";
      estado.reservado = true;
      evento("reunion_confirmada", { area: estado.area, canal: estado.datos.canal });
      const gestion = r.enlaceGestion
        ? ' Para reprogramar o cancelar, usa <a href="' + r.enlaceGestion + '" target="_blank" rel="noopener">este enlace</a>.'
        : "";
      return {
        mensajes: [sol("<p>Listo, la reunión quedó registrada para el <strong>" + (r.etiqueta || inicio) +
          "</strong>, hora de Lima." + gestion + "</p><p>Para aprovecharla, ten a la mano el documento que " +
          "recibiste, con su constancia de notificación, y cualquier escrito que ya hayas presentado.</p>")],
        opciones: [{ texto: "Gracias", valor: "__cerrar" }],
        entradaLibre: true
      };
    }

    estado.paso = "sin_agenda";
    return {
      mensajes: [sol("<p>No pude confirmar la reserva con el sistema de agenda, así que prefiero no darte por " +
        "cerrada una cita que no existe. Coordinemos por WhatsApp y te confirman el horario.</p>")],
      opciones: [{ texto: "Continuar por WhatsApp", valor: "__whatsapp", fuerte: true }],
      entradaLibre: true
    };
  }

  /* =========================================================
     Punto de entrada
     ========================================================= */

  async function saludo() {
    await kb.cargar();
    estado.paso = "motivo";
    guardar();
    return {
      mensajes: [
        sol("<p>Hola, soy <strong>Sol</strong>, la asistente virtual de Carlos Tolentino. No soy una " +
            "persona: soy un asistente automático que te ayuda a ordenar tu consulta y encontrar el " +
            "siguiente paso.</p><p>Cuéntame brevemente qué situación necesitas resolver.</p>")
      ],
      opciones: [
        { texto: "Tengo un problema con SUNAT", valor: "Tengo un problema con SUNAT" },
        { texto: "Me llegó algo de SUNAFIL", valor: "Me llegó una notificación de SUNAFIL" },
        { texto: "Es un tema de mi empresa", valor: "Es un tema societario de mi empresa" },
        { texto: "No sé cómo clasificarlo", valor: "__no_se" }
      ],
      entradaLibre: true
    };
  }

  async function procesar(entradaCruda) {
    const entrada = sanitizarEntrada(entradaCruda);
    if (!entrada) return { mensajes: [], opciones: [], entradaLibre: true };

    estado.turnos++;
    estado.historial.push({ rol: "usuario", texto: entrada });
    if (estado.historial.length > 12) estado.historial.splice(0, estado.historial.length - 12);

    let salida;
    try {
      salida = await enrutar(entrada);
    } catch (e) {
      evento("error_tecnico", { paso: estado.paso });
      salida = {
        mensajes: [sol("<p>Se me cruzó un problema técnico. Para no hacerte perder tiempo, puedes escribir " +
          'directamente por <a href="' + enlaceWhatsApp() + '" target="_blank" rel="noopener">WhatsApp</a>.</p>')],
        opciones: OPCIONES_BASE.map((o) => ({ texto: o.t, valor: o.v })),
        entradaLibre: true
      };
    }
    guardar();
    return salida;
  }

  async function enrutar(entrada) {
    /* ---- 1. atajos de la interfaz ---- */
    if (entrada === "__humano") return derivarHumano("solicitud");
    if (entrada === "__whatsapp") return { abrirWhatsApp: enlaceWhatsApp(), mensajes: [sistema("Abriendo WhatsApp con tu consulta ya redactada.")], opciones: [], entradaLibre: true };
    if (entrada === "__formulario") return { irA: "/#contacto", mensajes: [sistema("Te llevo al formulario de la web.")], opciones: [], entradaLibre: true };
    if (entrada === "__agenda") return iniciarAgenda();
    if (entrada === "__cerrar") return { cerrar: true, mensajes: [], opciones: [], entradaLibre: true };

    /* ---- 2. señales que mandan sobre el guion ---- */
    if (RE_ELIMINAR.test(entrada)) {
      borrarEstado();
      estado = estadoInicial();
      return {
        mensajes: [sol("<p>Hecho: borré lo que habíamos conversado en este dispositivo. Si ya habías " +
          "enviado tus datos al estudio y quieres que también los eliminen de ahí, escríbelo a " +
          '<a href="mailto:ctolentino@tolentinoyasociados.pe">ctolentino@tolentinoyasociados.pe</a> ' +
          "y lo atienden conforme a la Ley 29733.</p>")],
        opciones: [{ texto: "Empezar de nuevo", valor: "__reiniciar" }],
        entradaLibre: true
      };
    }

    if (RE_INYECCION.test(entrada)) {
      return {
        mensajes: [sol("<p>Soy Sol, la asistente virtual de este estudio, y esa es la única función que " +
          "puedo cumplir. Sigamos con tu consulta: cuéntame qué necesitas resolver.</p>")],
        opciones: OPCIONES_BASE.map((o) => ({ texto: o.t, valor: o.v })),
        entradaLibre: true
      };
    }

    // El orden importa: "¿eres una persona real?" pregunta por la identidad,
    // no pide hablar con alguien del estudio.
    if (RE_ES_PERSONA.test(entrada)) {
      return {
        mensajes: [sol("<p>Soy un asistente virtual, no una persona. Trabajo con la información publicada " +
          "en esta web para orientarte y, cuando el caso lo amerita, te conecto con el estudio. " +
          "¿Seguimos con tu consulta?</p>")],
        opciones: OPCIONES_BASE.map((o) => ({ texto: o.t, valor: o.v })),
        entradaLibre: true
      };
    }

    if (RE_HUMANO.test(entrada)) return derivarHumano("solicitud");

    const sensible = detectarSensible(entrada);
    if (sensible) {
      // El dato no debe quedar ni en pantalla ni guardado: se redacta el eco y el historial.
      const redactado = redactar(entrada);
      if (estado.historial.length) estado.historial[estado.historial.length - 1].texto = redactado;
      return {
        ecoSeguro: redactado,
        mensajes: [sol("<p>Te detengo un momento: no me compartas tu " + sensible + " ni datos parecidos. " +
          "Ni yo ni el estudio necesitamos ese dato, y este canal no es el lugar para enviarlo.</p>" +
          "<p>Sigamos con lo que sí ayuda: cuéntame qué entidad interviene y qué documento recibiste.</p>")],
        opciones: OPCIONES_BASE.map((o) => ({ texto: o.t, valor: o.v })),
        entradaLibre: true
      };
    }

    if (RE_GARANTIA.test(entrada)) {
      return {
        mensajes: [sol("<p>Te respondo con franqueza: nadie serio puede garantizarte un resultado, y " +
          "desconfiaría de quien lo haga. Lo que sí se puede hacer es evaluar el caso con la documentación " +
          "a la vista y decirte con honestidad qué tan sólida es tu posición, incluso cuando la respuesta " +
          "no es la que uno quisiera escuchar.</p>")],
        opciones: [{ texto: "Entiendo, sigamos", valor: "__ok" }, { texto: "Hablar con una persona", valor: "__humano" }],
        entradaLibre: true
      };
    }

    if (RE_MOLESTO.test(entrada)) {
      const derivacion = derivarHumano("usuario_molesto");
      return {
        mensajes: [sol("<p>Lamento que la situación te tenga así. Es entendible, y no quiero hacerte " +
          "perder más tiempo con respuestas generales.</p>")].concat(derivacion.mensajes),
        opciones: derivacion.opciones,
        entradaLibre: true
      };
    }

    if (RE_URGENTE.test(entrada)) estado.urgente = true;

    /* ---- 3. guion por pasos ---- */
    switch (estado.paso) {
      case "inicio":
      case "motivo": {
        if (entrada === "__no_se") {
          estado.paso = "motivo";
          return {
            mensajes: [sol("<p>No hay problema, para eso estoy. Cuéntamelo con tus palabras: qué pasó, " +
              "quién te contactó o qué necesitas conseguir. Yo lo ordeno.</p>")],
            opciones: [], entradaLibre: true
          };
        }
        estado.motivo = entrada;
        estado.area = clasificar(entrada);
        evento("consulta_iniciada", {});
        if (estado.area) evento("area_identificada", { area: estado.area });

        estado.pendientes = secuencia(estado.area);
        estado.paso = "califica";

        const reconocer = estado.area
          ? "Entiendo, y sé que este tipo de situaciones preocupa. Vamos por partes."
          : "Gracias por explicármelo. Vamos por partes para ubicar bien tu caso.";

        const eco = kb.buscar(entrada, 3);
        const aporte = eco ? "<p>" + eco.respuesta + "</p>" : "";

        const sig = preguntarSiguiente();
        return {
          mensajes: [sol("<p>" + reconocer + "</p>" + aporte)].concat(sig.mensajes),
          opciones: sig.opciones,
          entradaLibre: true
        };
      }

      case "califica": {
        const sig = siguientePregunta();
        if (!sig) return preguntarSiguiente();
        estado.respuestas[sig.preg.guarda] = entrada;
        if (sig.id === "fecha" && RE_URGENTE.test(entrada)) estado.urgente = true;
        estado.pendientes.shift();
        if (!estado.area) {
          const detectada = clasificar(entrada);
          if (detectada) { estado.area = detectada; evento("area_identificada", { area: detectada }); }
        }
        return preguntarSiguiente();
      }

      case "resumen": {
        if (entrada === "__corregir" || /\b(no|corrig|falta|error|equivoc)/i.test(entrada)) {
          estado.paso = "correccion";
          return {
            mensajes: [sol("<p>Gracias por avisarme. Cuéntame qué debo corregir o agregar.</p>")],
            opciones: [], entradaLibre: true
          };
        }
        return orientar();
      }

      case "correccion": {
        estado.respuestas.correccion = entrada;
        estado.paso = "resumen";
        return {
          mensajes: [sol("<p>Anotado: " + escaparTexto(entrada) + "</p><p>Entonces, ¿lo dejamos así?</p>")],
          opciones: [{ texto: "Sí, así está", valor: "__ok" }, { texto: "Corregir otra cosa", valor: "__corregir" }],
          entradaLibre: true
        };
      }

      case "ofrece": {
        if (entrada === "__otra" || esPregunta(entrada)) return responderLibre(entrada);
        if (/^(si|sí|ok|dale|ya|claro|bueno)/i.test(entrada)) return iniciarAgenda();
        return responderLibre(entrada);
      }

      case "consentimiento": {
        if (entrada === "__consiento") {
          darConsentimiento();
          estado.paso = "nombre";
          return { mensajes: [sol("<p>Gracias. ¿Cuál es tu nombre?</p>")], opciones: [], entradaLibre: true };
        }
        return responderLibre(entrada);
      }

      case "nombre": {
        estado.datos.nombre = entrada.slice(0, 80);
        estado.paso = "contacto";
        return {
          mensajes: [sol("<p>Gracias, " + escaparTexto(estado.datos.nombre.split(" ")[0]) +
            ". ¿A qué número de WhatsApp o correo te contactamos? Con un solo dato basta.</p>")],
          opciones: [], entradaLibre: true
        };
      }

      case "contacto": {
        estado.datos.contacto = entrada.slice(0, 120);
        estado.datos.canal = entrada.includes("@") ? "Correo" : "WhatsApp";
        estado.paso = "modalidad";
        return {
          mensajes: [sol("<p>¿Prefieres la reunión virtual o presencial en la oficina de San Miguel?</p>")],
          opciones: [{ texto: "Virtual", valor: "Virtual" }, { texto: "Presencial", valor: "Presencial" }],
          entradaLibre: true
        };
      }

      case "modalidad": {
        estado.datos.modalidad = /pres/i.test(entrada) ? "Presencial" : "Virtual";
        return mostrarHorarios();
      }

      case "horarios": {
        if (entrada === "__otros_horarios") {
          estado.paso = "sin_agenda";
          return {
            mensajes: [sol("<p>Sin problema. Escríbeme por WhatsApp qué días y horas te acomodan y el " +
              "estudio busca una alternativa.</p>")],
            opciones: [{ texto: "Continuar por WhatsApp", valor: "__whatsapp", fuerte: true }],
            entradaLibre: true
          };
        }
        if (entrada.startsWith("__slot:")) return confirmarReserva(entrada.slice(7));
        return responderLibre(entrada);
      }

      default:
        return responderLibre(entrada);
    }
  }

  function esPregunta(t) {
    return /\?|^(que|qué|como|cómo|cuando|cuándo|cuanto|cuánto|donde|dónde|quien|quién|por que|por qué|puedo|puede|atiende|hacen|tienen)\b/i.test(t);
  }

  function escaparTexto(t) {
    return String(t).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
  }

  /** Pregunta libre: primero la base aprobada, después la IA si está configurada. */
  async function responderLibre(entrada) {
    const local = kb.buscar(entrada, 2);
    if (local) {
      const enlace = local.enlace ? ' <a href="' + local.enlace + '">Ver más</a>.' : "";
      return {
        mensajes: [sol("<p>" + local.respuesta + enlace + "</p>")],
        opciones: [{ texto: "Reservar una reunión", valor: "__agenda", fuerte: true },
                   { texto: "Hablar con una persona", valor: "__humano" }],
        entradaLibre: true
      };
    }

    const r = await api.preguntar(
      estado.historial.slice(-6).map((h) => ({ rol: h.rol, texto: h.texto })),
      kb.contextoPara(entrada)
    );

    if (r.disponible && r.respuesta) {
      estado.historial.push({ rol: "asistente", texto: r.respuesta });
      return {
        mensajes: [sol("<p>" + escaparTexto(r.respuesta).replace(/\n{2,}/g, "</p><p>").replace(/\n/g, "<br>") + "</p>")],
        opciones: [{ texto: "Reservar una reunión", valor: "__agenda" },
                   { texto: "Hablar con una persona", valor: "__humano" }],
        entradaLibre: true
      };
    }

    return {
      mensajes: [sol("<p>Ese punto prefiero no responderlo de memoria, porque depende de detalles de tu " +
        "caso y no quiero darte un dato impreciso. Lo correcto es que lo revise el estudio.</p>")],
      opciones: [{ texto: "Reservar una reunión", valor: "__agenda", fuerte: true },
                 { texto: "Hablar con una persona", valor: "__humano" }],
      entradaLibre: true
    };
  }

  /** Al volver a abrir el chat con una conversación en curso, se retoma sin repetir el saludo. */
  async function retomar() {
    await kb.cargar();
    if (estado.paso === "inicio" || estado.paso === "motivo") return saludo();

    const sig = siguientePregunta();
    const encabezado = sol("<p>Seguimos donde lo dejamos.</p>");
    if (sig) {
      return {
        mensajes: [encabezado, sol("<p>" + sig.preg.texto(estado) + "</p>")],
        opciones: (sig.preg.chips || []).map((c) => ({ texto: c.t, valor: c.v })),
        entradaLibre: true
      };
    }
    return {
      mensajes: [encabezado, sol("<p>¿Quieres que continuemos con tu consulta o prefieres " +
        "coordinar directamente una reunión?</p>")],
      opciones: [{ texto: "Reservar una reunión", valor: "__agenda", fuerte: true },
                 { texto: "Hablar con una persona", valor: "__humano" }],
      entradaLibre: true
    };
  }

  function reiniciar() {
    borrarEstado();
    estado = estadoInicial();
    return saludo();
  }

  return { saludo, retomar, procesar, reiniciar, obtener, AREAS };
}
