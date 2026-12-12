/* =========================================================
   carlostolentino.pe | main.js
   Progresivo: la página funciona completa sin este archivo.
   ========================================================= */
(function () {
  "use strict";

  var WA_NUMBER = "51994182590";
  var MAIL = "ctolentino@tolentinoyasociados.pe";

  /* ---------- año del footer ---------- */
  var y = document.querySelector("[data-year]");
  if (y) y.textContent = new Date().getFullYear();

  /* ---------- modo claro y oscuro ---------- */
  var root = document.documentElement;
  var toggle = document.querySelector("[data-theme-toggle]");

  function currentTheme() {
    var set = root.getAttribute("data-theme");
    if (set === "dark" || set === "light") return set;
    return window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
  }
  function syncToggle() {
    if (!toggle) return;
    var dark = currentTheme() === "dark";
    toggle.setAttribute("aria-label", dark ? "Cambiar a modo claro" : "Cambiar a modo oscuro");
    toggle.setAttribute("title", dark ? "Modo claro" : "Modo oscuro");
    toggle.setAttribute("aria-pressed", dark ? "true" : "false");
  }
  syncToggle();
  if (toggle) {
    toggle.addEventListener("click", function () {
      var next = currentTheme() === "dark" ? "light" : "dark";
      root.setAttribute("data-theme", next);
      try { localStorage.setItem("ctb-theme", next); } catch (e) {}
      syncToggle();
    });
  }

  /* ---------- menú móvil ---------- */
  var menuBtn = document.querySelector("[data-menu-btn]");
  var menu = document.getElementById("menu-movil");

  function openMenu() {
    if (!menu) return;
    menu.hidden = false;
    menuBtn.setAttribute("aria-expanded", "true");
    document.body.classList.add("menu-open");
    var first = menu.querySelector("a");
    if (first) first.focus();
  }
  function closeMenu(returnFocus) {
    if (!menu || menu.hidden) return;
    menu.hidden = true;
    menuBtn.setAttribute("aria-expanded", "false");
    document.body.classList.remove("menu-open");
    if (returnFocus) menuBtn.focus();
  }
  if (menuBtn && menu) {
    menuBtn.addEventListener("click", function () {
      menu.hidden ? openMenu() : closeMenu(true);
    });
    menu.addEventListener("click", function (e) {
      if (e.target.closest("a")) closeMenu(false);
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape") closeMenu(true);
    });
    document.addEventListener("click", function (e) {
      if (menu.hidden) return;
      if (menu.contains(e.target) || menuBtn.contains(e.target)) return;
      closeMenu(false);
    });
    window.addEventListener("resize", function () {
      if (window.innerWidth >= 960) closeMenu(false);
    });
  }

  /* ---------- apariciones al hacer scroll ---------- */
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var items = document.querySelectorAll(".rv");
  if (reduce || !("IntersectionObserver" in window)) {
    Array.prototype.forEach.call(items, function (el) { el.classList.add("in"); });
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e, i) {
        if (!e.isIntersecting) return;
        var el = e.target;
        setTimeout(function () { el.classList.add("in"); }, i * 65);
        io.unobserve(el);
      });
    }, { threshold: 0.14, rootMargin: "0px 0px -6% 0px" });
    Array.prototype.forEach.call(items, function (el) { io.observe(el); });
  }

  /* ---------- formulario de consulta ---------- */
  var form = document.getElementById("form-consulta");
  if (!form) return;

  var msg = document.getElementById("form-msg");
  var btn = form.querySelector("button[type=submit]");
  var enviando = false;

  function fieldOf(el) { return el.closest(".field") || el.closest(".consent-wrap"); }

  function marcar(el, invalido) {
    if (invalido) {
      el.setAttribute("aria-invalid", "true");
      var f = fieldOf(el);
      var e = f && f.querySelector(".err");
      if (e) el.setAttribute("aria-describedby", e.id);
    } else {
      el.removeAttribute("aria-invalid");
    }
  }

  form.addEventListener("input", function (e) {
    if (e.target.matches("input,select,textarea")) marcar(e.target, false);
  });

  function validar() {
    var primero = null;
    var campos = form.querySelectorAll("[required]");
    Array.prototype.forEach.call(campos, function (el) {
      var ok = el.type === "checkbox" ? el.checked : (el.checkValidity() && el.value.trim() !== "");
      marcar(el, !ok);
      if (!ok && !primero) primero = el;
    });
    if (primero) {
      primero.focus();
      return false;
    }
    return true;
  }

  function setMsg(texto, tipo) {
    msg.textContent = texto;
    msg.className = "form-msg " + (tipo || "");
  }

  function resumen(d) {
    return "Consulta desde carlostolentino.pe\n" +
      "Nombre: " + d.nombre + "\n" +
      "Contacto: " + d.contacto + "\n" +
      "Canal preferido: " + (d.canal || "no indicado") + "\n" +
      "Materia: " + d.materia + "\n\n" + d.mensaje;
  }

  function enlaceWA(d) {
    return "https://wa.me/" + WA_NUMBER + "?text=" + encodeURIComponent(resumen(d));
  }

  /* El botón dice "Enviar por WhatsApp" cuando el canal elegido es WhatsApp. */
  var TEXTO_CORREO = btn.textContent;
  function canalElegido() {
    var r = form.querySelector('input[name="canal"]:checked');
    return r ? r.value : "";
  }
  function etiquetaBoton() {
    if (enviando) return;
    btn.textContent = canalElegido() === "WhatsApp" ? "Enviar por WhatsApp" : TEXTO_CORREO;
  }
  Array.prototype.forEach.call(form.querySelectorAll('input[name="canal"]'), function (r) {
    r.addEventListener("change", etiquetaBoton);
  });
  etiquetaBoton();

  function botonWA(d, texto) {
    setMsg(texto, "ok");
    var caja = document.createElement("div");
    caja.className = "fallback-actions";
    var enlace = document.createElement("a");
    enlace.className = "btn btn-primary";
    enlace.target = "_blank";
    enlace.rel = "noopener";
    enlace.href = enlaceWA(d);
    enlace.textContent = "Abrir WhatsApp";
    caja.appendChild(enlace);
    msg.appendChild(caja);
  }

  function copiaCorreo(datos) {
    var key = datos.access_key;
    if (!key || key.indexOf("TU_ACCESS_KEY") === 0) return Promise.resolve(false);
    return fetch("https://api.web3forms.com/submit", {
      method: "POST",
      keepalive: true,
      headers: { "Content-Type": "application/json", Accept: "application/json" },
      body: JSON.stringify(datos)
    })
      .then(function (r) { return r.json(); })
      .then(function (res) { return !!(res && res.success); })
      .catch(function () { return false; });
  }

  function respaldo(d, texto) {
    var cuerpo = resumen(d);
    setMsg(texto, "ok");

    var box = document.createElement("div");
    box.className = "fallback-actions";

    var wa = document.createElement("a");
    wa.className = "btn btn-primary";
    wa.target = "_blank";
    wa.rel = "noopener";
    wa.href = "https://wa.me/" + WA_NUMBER + "?text=" + encodeURIComponent(cuerpo);
    wa.textContent = "Enviar por WhatsApp";

    var mail = document.createElement("a");
    mail.className = "btn btn-ghost";
    mail.href = "mailto:" + MAIL + "?subject=" +
      encodeURIComponent("Consulta desde la web") + "&body=" + encodeURIComponent(cuerpo);
    mail.textContent = "Enviar por correo";

    box.appendChild(wa);
    box.appendChild(mail);
    msg.appendChild(box);
  }

  form.addEventListener("submit", function (ev) {
    ev.preventDefault();
    if (enviando) return;

    if (!validar()) {
      setMsg("Revisa los campos marcados antes de enviar.", "bad");
      return;
    }

    var datos = {};
    new FormData(form).forEach(function (v, k) { datos[k] = v; });
    if (datos.botcheck) return;

    // Si el medio de contacto es un correo, se usa como remitente para poder responder.
    if (datos.contacto && datos.contacto.indexOf("@") > 0) datos.email = datos.contacto.trim();

    // Canal WhatsApp: se abre el chat dentro del mismo clic (sin bloqueo de ventanas)
    // y, en paralelo, se envía la copia al correo por Web3Forms como respaldo.
    if (datos.canal === "WhatsApp") {
      var url = enlaceWA(datos);
      var ventana = null;
      try { ventana = window.open(url, "_blank"); } catch (e) { ventana = null; }
      if (ventana) { try { ventana.opener = null; } catch (e) {} }
      var copia = JSON.parse(JSON.stringify(datos));
      copia.subject = (datos.subject || "Nueva consulta") + " (enviada también por WhatsApp)";
      copiaCorreo(copia).then(function (ok) {
        if (ok) form.reset();
        etiquetaBoton();
      });
      botonWA(datos, ventana
        ? "Se abrió WhatsApp con tu consulta ya escrita: solo toca Enviar. Si no se abrió, usa este botón."
        : "Toca el botón para abrir WhatsApp con tu consulta ya escrita y enviarla.");
      return;
    }

    var key = datos.access_key;
    if (!key || key.indexOf("TU_ACCESS_KEY") === 0) {
      respaldo(datos, "Elige por dónde quieres enviarme tu consulta. Tus datos ya están en el mensaje.");
      return;
    }

    enviando = true;
    btn.setAttribute("aria-busy", "true");
    var textoBtn = btn.textContent;
    btn.textContent = "Enviando";
    setMsg("Enviando tu consulta.", "");

    fetch("https://api.web3forms.com/submit", {
      method: "POST",
      headers: { "Content-Type": "application/json", Accept: "application/json" },
      body: JSON.stringify(datos)
    })
      .then(function (r) { return r.json(); })
      .then(function (res) {
        if (res && res.success) {
          form.reset();
          setMsg("Consulta recibida. Te respondo dentro de las siguientes 24 horas hábiles.", "ok");
        } else {
          respaldo(datos, "No se pudo enviar el formulario. Puedes hacerme llegar la consulta por estas vías.");
        }
      })
      .catch(function () {
        respaldo(datos, "No se pudo enviar el formulario. Puedes hacerme llegar la consulta por estas vías.");
      })
      .then(function () {
        enviando = false;
        btn.removeAttribute("aria-busy");
        btn.textContent = textoBtn;
        etiquetaBoton();
      });
  });
})();
