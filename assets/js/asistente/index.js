/**
 * index.js
 * Arranque de Sol. Une el motor conversacional con la interfaz.
 *
 * Configuración opcional desde la página, antes de cargar este módulo:
 *   window.SOL_PERSISTENCIA = false;  // no conservar la conversación entre páginas
 *   window.SOL_AUTO = false;          // no abrir solo nunca
 */

import { crearFlujo } from "./flujo.js?v=20261212";
import { crearUI } from "./ui.js?v=20261231";
import { vigilarAbandono } from "./analitica.js";

if (typeof window.SOL_PERSISTENCIA === "undefined") window.SOL_PERSISTENCIA = true;

const flujo = crearFlujo();
let iniciado = false;

const ui = crearUI({
  onEnviar: (valor) => flujo.procesar(valor),
  onReiniciar: () => { iniciado = true; return flujo.reiniciar(); },
  onCerrar: () => {}
});

ui.alAbrir(async () => {
  if (iniciado) return;
  iniciado = true;
  ui.aplicar(await flujo.retomar());
});

vigilarAbandono(flujo.obtener);

/* Enlaces del sitio que abren el asistente: <a href="#sol"> o [data-sol-abrir] */
document.addEventListener("click", (e) => {
  const t = e.target.closest('[data-sol-abrir], a[href="#sol"]');
  if (!t) return;
  e.preventDefault();
  ui.abrir();
});

/* Punto de acceso para depuración y para futuras integraciones del sitio. */
window.Sol = { abrir: ui.abrir, cerrar: ui.cerrar, estado: flujo.obtener };
