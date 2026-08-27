/**
 * ui.js
 * Interfaz del widget: render, foco, teclado y estados.
 * No contiene lógica conversacional; solo pinta lo que le entrega el flujo.
 */

import { evento } from "./analitica.js";

const ICO = {
  chat: '<svg viewBox="0 0 256 256" fill="currentColor" aria-hidden="true"><path d="M216,48H40A16,16,0,0,0,24,64V224a15.85,15.85,0,0,0,9.24,14.5A16.13,16.13,0,0,0,40,240a15.89,15.89,0,0,0,10.25-3.78.69.69,0,0,0,.13-.11L82.5,208H216a16,16,0,0,0,16-16V64A16,16,0,0,0,216,48ZM40,224h0ZM216,192H82.5a16,16,0,0,0-10.3,3.75l-.12.11L40,224V64H216Z"/></svg>',
  cerrar: '<svg viewBox="0 0 256 256" fill="currentColor" aria-hidden="true"><path d="M205.66,194.34a8,8,0,0,1-11.32,11.32L128,139.31,61.66,205.66a8,8,0,0,1-11.32-11.32L116.69,128,50.34,61.66A8,8,0,0,1,61.66,50.34L128,116.69l66.34-66.35a8,8,0,0,1,11.32,11.32L139.31,128Z"/></svg>',
  minimizar: '<svg viewBox="0 0 256 256" fill="currentColor" aria-hidden="true"><path d="M224,128a8,8,0,0,1-8,8H40a8,8,0,0,1,0-16H216A8,8,0,0,1,224,128Z"/></svg>',
  enviar: '<svg viewBox="0 0 256 256" fill="currentColor" aria-hidden="true"><path d="M231.87,114,88.09,26.83A16,16,0,0,0,64.32,45.7L98.13,128,64.32,210.3A16,16,0,0,0,80,232a16.09,16.09,0,0,0,8.12-2.24L231.86,142a16,16,0,0,0,0-28Zm-8.25,14.34L79.83,215.55a.15.15,0,0,1-.15,0L112.36,136H176a8,8,0,0,0,0-16H112.36L79.68,40.43l.15,0,143.79,87.2a.15.15,0,0,1,0,.27Z"/></svg>'
};

export function crearUI({ onEnviar, onReiniciar, onCerrar }) {
  const raiz = document.createElement("div");
  raiz.className = "sol";
  raiz.innerHTML = `
    <button class="sol-lanzador" type="button" aria-expanded="false" aria-controls="sol-panel"
            aria-label="¿Conversamos? Abrir el chat con Sol, asistente virtual">
      ${ICO.chat}
      <span class="sol-lanzador-texto">¿Conversamos?</span>
      <span class="sol-punto" aria-hidden="true"></span>
    </button>

    <section class="sol-panel" id="sol-panel" role="dialog" aria-modal="false"
             aria-labelledby="sol-titulo" hidden>
      <header class="sol-cab">
        <span class="sol-avatar" aria-hidden="true">S</span>
        <span class="sol-ident">
          <b id="sol-titulo">Sol</b>
          <span><span class="sol-punto" aria-hidden="true"></span> Asistente virtual · en línea</span>
        </span>
        <button class="sol-cab-btn" type="button" data-sol-reiniciar
                aria-label="Reiniciar la conversación" title="Reiniciar la conversación">
          <svg viewBox="0 0 256 256" fill="currentColor" aria-hidden="true"><path d="M197.67,186.37a8,8,0,0,1,0,11.29C196.58,198.73,170.82,224,128,224c-37.39,0-64.53-22.4-80-39.85V208a8,8,0,0,1-16,0V160a8,8,0,0,1,8-8H88a8,8,0,0,1,0,16H55.44C67.76,183.35,93,208,128,208c36,0,58.14-21.46,58.36-21.68A8,8,0,0,1,197.67,186.37ZM216,40a8,8,0,0,0-8,8V71.85C192.53,54.4,165.39,32,128,32,85.18,32,59.42,57.27,58.34,58.34a8,8,0,0,0,11.3,11.34C69.86,69.46,92,48,128,48c35,0,60.24,24.65,72.56,40H168a8,8,0,0,0,0,16h48a8,8,0,0,0,8-8V48A8,8,0,0,0,216,40Z"/></svg>
        </button>
        <button class="sol-cab-btn" type="button" data-sol-cerrar aria-label="Cerrar el chat">
          ${ICO.cerrar}
        </button>
      </header>

      <p class="sol-aviso">
        Orientación inicial automatizada. No sustituye la evaluación profesional del caso ni crea
        relación abogado-cliente. <a href="/politica-de-privacidad/">Privacidad</a>.
      </p>

      <div class="sol-hilo" id="sol-hilo" role="log" aria-live="polite" aria-relevant="additions text"
           aria-label="Conversación con Sol" tabindex="0"></div>

      <div class="sol-opciones" id="sol-opciones"></div>

      <div class="sol-pie">
        <form class="sol-form" id="sol-form">
          <label class="sol-oculto" for="sol-entrada" style="position:absolute;left:-9999px">
            Escribe tu mensaje
          </label>
          <textarea id="sol-entrada" name="mensaje" rows="1" placeholder="Escribe tu consulta"
                    autocomplete="off" maxlength="1200"></textarea>
          <button class="sol-enviar" type="submit" aria-label="Enviar mensaje">${ICO.enviar}</button>
        </form>
        <div class="sol-acciones">
          <button class="sol-accion" type="button" data-sol-humano>Hablar con una persona</button>
          <button class="sol-accion" type="button" data-sol-agenda>Reservar una reunión</button>
        </div>
        <p class="sol-estado" id="sol-estado" role="status" aria-live="polite"></p>
      </div>
    </section>`;

  document.body.appendChild(raiz);

  const lanzador = raiz.querySelector(".sol-lanzador");
  const panel = raiz.querySelector(".sol-panel");
  const hilo = raiz.querySelector("#sol-hilo");
  const opciones = raiz.querySelector("#sol-opciones");
  const form = raiz.querySelector("#sol-form");
  const entrada = raiz.querySelector("#sol-entrada");
  const enviar = raiz.querySelector(".sol-enviar");
  const estado = raiz.querySelector("#sol-estado");

  let abierto = false;
  let ultimoFoco = null;

  /* ---------- apertura y cierre ---------- */
  function abrir() {
    if (abierto) return;
    abierto = true;
    ultimoFoco = document.activeElement;
    panel.hidden = false;
    lanzador.setAttribute("aria-expanded", "true");
    if (window.matchMedia("(max-width: 719px)").matches) document.body.classList.add("sol-abierto");
    entrada.focus();
    evento("chat_abierto", {});
    if (typeof onAbrir === "function") onAbrir();
  }

  let onAbrir = null;
  function alAbrir(fn) { onAbrir = fn; }

  function cerrar() {
    if (!abierto) return;
    abierto = false;
    panel.hidden = true;
    lanzador.setAttribute("aria-expanded", "false");
    document.body.classList.remove("sol-abierto");
    (ultimoFoco && ultimoFoco.focus) ? ultimoFoco.focus() : lanzador.focus();
    evento("chat_cerrado", {});
    if (typeof onCerrar === "function") onCerrar();
  }

  lanzador.addEventListener("click", abrir);
  raiz.querySelector("[data-sol-cerrar]").addEventListener("click", cerrar);
  document.addEventListener("keydown", (e) => { if (e.key === "Escape" && abierto) cerrar(); });

  /* ---------- pintado de mensajes ---------- */
  function hora() {
    return new Date().toLocaleTimeString("es-PE", { hour: "2-digit", minute: "2-digit" });
  }

  function pintar(tipo, contenido) {
    const li = document.createElement("div");
    if (tipo === "sistema") {
      li.className = "sol-msg sol-sistema";
      li.textContent = contenido;
    } else {
      li.className = "sol-msg " + (tipo === "usuario" ? "sol-de-usuario" : "sol-de-sol");
      const burbuja = document.createElement("div");
      burbuja.className = "sol-burbuja";
      if (tipo === "usuario") burbuja.textContent = contenido;
      else burbuja.innerHTML = contenido;
      const sello = document.createElement("span");
      sello.className = "sol-hora";
      sello.textContent = (tipo === "usuario" ? "Tú" : "Sol") + " · " + hora();
      li.appendChild(burbuja);
      li.appendChild(sello);
    }
    hilo.appendChild(li);
    hilo.scrollTop = hilo.scrollHeight;
    return li;
  }

  let burbujaEscribiendo = null;
  let ultimoEco = null;
  function escribiendo(activo) {
    if (activo) {
      if (burbujaEscribiendo) return;
      burbujaEscribiendo = document.createElement("div");
      burbujaEscribiendo.className = "sol-msg sol-de-sol sol-tecleando";
      burbujaEscribiendo.setAttribute("aria-hidden", "true");
      burbujaEscribiendo.innerHTML =
        '<div class="sol-burbuja sol-escribiendo"><i></i><i></i><i></i></div>';
      hilo.appendChild(burbujaEscribiendo);
      hilo.scrollTop = hilo.scrollHeight;
      estado.textContent = "Sol está escribiendo";
    } else if (burbujaEscribiendo) {
      burbujaEscribiendo.remove();
      burbujaEscribiendo = null;
      estado.textContent = "";
    }
  }

  function mostrarOpciones(lista, horarios) {
    opciones.innerHTML = "";
    (horarios || []).forEach((h) => {
      const b = document.createElement("button");
      b.type = "button";
      b.className = "sol-horario";
      b.style.width = "100%";
      b.innerHTML = '<span style="color:inherit">' + escapar(h.etiqueta) + "</span>";
      b.addEventListener("click", () => enviarValor("__slot:" + h.inicio, h.etiqueta));
      opciones.appendChild(b);
    });
    (lista || []).forEach((o) => {
      const b = document.createElement("button");
      b.type = "button";
      b.className = "sol-chip" + (o.fuerte ? " sol-chip-fuerte" : "");
      b.textContent = o.texto;
      b.addEventListener("click", () => enviarValor(o.valor, o.texto));
      opciones.appendChild(b);
    });
  }

  function escapar(t) {
    return String(t).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
  }

  /* ---------- envío ---------- */
  let ocupado = false;

  async function enviarValor(valor, etiquetaVisible) {
    if (ocupado) return;
    const visible = etiquetaVisible || valor;
    if (!String(valor).startsWith("__")) ultimoEco = pintar("usuario", visible);
    else if (etiquetaVisible) ultimoEco = pintar("usuario", etiquetaVisible);
    else ultimoEco = null;
    opciones.innerHTML = "";
    await correr(valor);
  }

  async function correr(valor) {
    ocupado = true;
    enviar.disabled = true;
    escribiendo(true);
    try {
      const r = await onEnviar(valor);
      await esperar(r && r.mensajes && r.mensajes.length ? 420 : 120);
      escribiendo(false);
      aplicar(r);
    } catch (e) {
      escribiendo(false);
      estado.textContent = "No pude procesar tu mensaje. Vuelve a intentarlo.";
      estado.classList.add("sol-error");
      evento("error_tecnico", { paso: "ui" });
    } finally {
      ocupado = false;
      enviar.disabled = false;
    }
  }

  function aplicar(r) {
    if (!r) return;
    estado.classList.remove("sol-error");
    /* Si el motor detectó un dato sensible, el eco en pantalla se reemplaza por la versión redactada. */
    if (r.ecoSeguro && ultimoEco) {
      const b = ultimoEco.querySelector(".sol-burbuja");
      if (b) b.textContent = r.ecoSeguro;
      ultimoEco = null;
    }
    (r.mensajes || []).forEach((m) => {
      if (m.tipo === "sistema") pintar("sistema", m.texto);
      else pintar("sol", m.html);
    });
    mostrarOpciones(r.opciones, r.horarios);
    entrada.disabled = r.entradaLibre === false;
    entrada.placeholder = r.entradaLibre === false
      ? "Elige una de las opciones de arriba"
      : "Escribe tu consulta";
    if (r.abrirWhatsApp) window.open(r.abrirWhatsApp, "_blank", "noopener");
    if (r.irA) window.location.href = r.irA;
    if (r.cerrar) setTimeout(cerrar, 900);
    hilo.scrollTop = hilo.scrollHeight;
  }

  const esperar = (ms) => new Promise((res) => setTimeout(res, ms));

  form.addEventListener("submit", (e) => {
    e.preventDefault();
    const t = entrada.value.trim();
    if (!t || ocupado) return;
    entrada.value = "";
    entrada.style.height = "auto";
    ultimoEco = pintar("usuario", t);
    opciones.innerHTML = "";
    correr(t);
  });

  entrada.addEventListener("input", () => {
    entrada.style.height = "auto";
    entrada.style.height = Math.min(entrada.scrollHeight, 120) + "px";
  });

  entrada.addEventListener("keydown", (e) => {
    if (e.key === "Enter" && !e.shiftKey) { e.preventDefault(); form.requestSubmit(); }
  });

  raiz.querySelector("[data-sol-humano]").addEventListener("click", () => enviarValor("__humano", "Hablar con una persona"));
  raiz.querySelector("[data-sol-agenda]").addEventListener("click", () => enviarValor("__agenda", "Reservar una reunión"));
  raiz.querySelector("[data-sol-reiniciar]").addEventListener("click", async () => {
    hilo.innerHTML = "";
    opciones.innerHTML = "";
    estado.textContent = "";
    aplicar(await onReiniciar());
  });

  return { abrir, cerrar, aplicar, alAbrir, estaAbierto: () => abierto };
}
