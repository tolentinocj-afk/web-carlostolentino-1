# -*- coding: utf-8 -*-
"""Generador estático de carlostolentino.pe. Ejecutar desde la raíz del proyecto:
       python3 _original/build.py
"""
import os, json, io

SITE   = "https://carlostolentino.pe"
MAIL   = "ctolentino@tolentinoyasociados.pe"
TEL    = "+51994182590"
TEL_TXT= "994182590"
WA     = "51994182590"
WA_MSG = "Hola%20Dr.%20Tolentino%2C%20quisiera%20una%20consulta."
REV    = "2026-12-31"
REV_TXT= "31 de diciembre de 2026"
# Vigencia de la política de privacidad: solo cambia si cambia la política.
PRIVACIDAD_TXT = "27 de agosto de 2026"
ACCESS_KEY = "c8adfba4-8d2b-4cdb-b368-1652ff09aaf6"

ICON = {
"wa":'<svg viewBox="0 0 256 256" fill="currentColor" aria-hidden="true" focusable="false"><path d="M187.58,144.84l-32-16a8,8,0,0,0-8,.5l-14.69,9.8a40.55,40.55,0,0,1-16-16l9.8-14.69a8,8,0,0,0,.5-8l-16-32A8,8,0,0,0,104,64a40,40,0,0,0-40,40,88.1,88.1,0,0,0,88,88,40,40,0,0,0,40-40A8,8,0,0,0,187.58,144.84ZM152,176a72.08,72.08,0,0,1-72-72A24,24,0,0,1,99.29,80.46l11.48,23L101,118a8,8,0,0,0-.73,7.51,56.47,56.47,0,0,0,30.15,30.15A8,8,0,0,0,138,155l14.61-9.74,23,11.48A24,24,0,0,1,152,176ZM128,24A104,104,0,0,0,36.18,176.88L24.83,210.93a16,16,0,0,0,20.24,20.24l34.05-11.35A104,104,0,1,0,128,24Zm0,192a87.87,87.87,0,0,1-44.06-11.81,8,8,0,0,0-6.54-.67L40,216,52.47,178.6a8,8,0,0,0-.66-6.54A88,88,0,1,1,128,216Z"/></svg>',
"mail":'<svg viewBox="0 0 256 256" fill="currentColor" aria-hidden="true" focusable="false"><path d="M224,48H32a8,8,0,0,0-8,8V192a16,16,0,0,0,16,16H216a16,16,0,0,0,16-16V56A8,8,0,0,0,224,48ZM203.43,64,128,133.15,52.57,64ZM216,192H40V74.19l82.59,75.71a8,8,0,0,0,10.82,0L216,74.19V192Z"/></svg>',
"pin":'<svg viewBox="0 0 256 256" fill="currentColor" aria-hidden="true" focusable="false"><path d="M128,64a40,40,0,1,0,40,40A40,40,0,0,0,128,64Zm0,64a24,24,0,1,1,24-24A24,24,0,0,1,128,128Zm0-112a88.1,88.1,0,0,0-88,88c0,31.4,14.51,64.68,42,96.25a254.19,254.19,0,0,0,41.45,38.3,8,8,0,0,0,9.18,0A254.19,254.19,0,0,0,174,200.25c27.45-31.57,42-64.85,42-96.25A88.1,88.1,0,0,0,128,16Zm0,206c-16.53-13-72-60.75-72-118a72,72,0,0,1,144,0C200,161.23,144.53,209,128,222Z"/></svg>',
"in":'<svg viewBox="0 0 256 256" fill="currentColor" aria-hidden="true" focusable="false"><path d="M216,24H40A16,16,0,0,0,24,40V216a16,16,0,0,0,16,16H216a16,16,0,0,0,16-16V40A16,16,0,0,0,216,24Zm0,192H40V40H216V216ZM96,112v64a8,8,0,0,1-16,0V112a8,8,0,0,1,16,0Zm88,28v36a8,8,0,0,1-16,0V140a20,20,0,0,0-40,0v36a8,8,0,0,1-16,0V112a8,8,0,0,1,15.79-1.78A36,36,0,0,1,184,140ZM100,84A12,12,0,1,1,88,72,12,12,0,0,1,100,84Z"/></svg>',
"fb":'<svg viewBox="0 0 256 256" fill="currentColor" aria-hidden="true" focusable="false"><path d="M128,24A104,104,0,1,0,232,128,104.11,104.11,0,0,0,128,24Zm8,191.63V152h24a8,8,0,0,0,0-16H136V112a16,16,0,0,1,16-16h16a8,8,0,0,0,0-16H152a32,32,0,0,0-32,32v24H96a8,8,0,0,0,0,16h24v63.63a88,88,0,1,1,16,0Z"/></svg>',
"arrow":'<svg viewBox="0 0 256 256" fill="currentColor" aria-hidden="true" focusable="false"><path d="M221.66,133.66l-72,72a8,8,0,0,1-11.32-11.32L196.69,136H40a8,8,0,0,1,0-16H196.69L138.34,61.66a8,8,0,0,1,11.32-11.32l72,72A8,8,0,0,1,221.66,133.66Z"/></svg>',
"check":'<svg viewBox="0 0 256 256" fill="currentColor" aria-hidden="true" focusable="false"><path d="M232,128A104,104,0,1,1,128,24,104.13,104.13,0,0,1,232,128Zm-16,0a88,88,0,1,0-88,88A88.1,88.1,0,0,0,216,128ZM173.66,98.34a8,8,0,0,0-11.32,0L112,148.69,93.66,130.34a8,8,0,0,0-11.32,11.32l24,24a8,8,0,0,0,11.32,0l56-56A8,8,0,0,0,173.66,98.34Z"/></svg>',
"sun":'<svg class="icon-sun" viewBox="0 0 256 256" fill="currentColor" aria-hidden="true" focusable="false"><path d="M120,40V16a8,8,0,0,1,16,0V40a8,8,0,0,1-16,0Zm72,88a64,64,0,1,1-64-64A64.07,64.07,0,0,1,192,128Zm-16,0a48,48,0,1,0-48,48A48.05,48.05,0,0,0,176,128ZM58.34,69.66A8,8,0,0,0,69.66,58.34l-16-16A8,8,0,0,0,42.34,53.66Zm0,116.68-16,16a8,8,0,0,0,11.32,11.32l16-16a8,8,0,0,0-11.32-11.32ZM192,72a8,8,0,0,0,5.66-2.34l16-16a8,8,0,0,0-11.32-11.32l-16,16A8,8,0,0,0,192,72Zm5.66,114.34a8,8,0,0,0-11.32,11.32l16,16a8,8,0,0,0,11.32-11.32ZM48,128a8,8,0,0,0-8-8H16a8,8,0,0,0,0,16H40A8,8,0,0,0,48,128Zm80,80a8,8,0,0,0-8,8v24a8,8,0,0,0,16,0V216A8,8,0,0,0,128,208Zm112-88H216a8,8,0,0,0,0,16h24a8,8,0,0,0,0-16Z"/></svg>',
"moon":'<svg class="icon-moon" viewBox="0 0 256 256" fill="currentColor" aria-hidden="true" focusable="false"><path d="M233.54,142.23a8,8,0,0,0-8-2,88.08,88.08,0,0,1-109.8-109.8,8,8,0,0,0-10-10,104.84,104.84,0,0,0-52.91,37A104,104,0,0,0,136,224a103.09,103.09,0,0,0,62.52-20.88,104.84,104.84,0,0,0,37-52.91A8,8,0,0,0,233.54,142.23ZM188.9,190.34A88,88,0,0,1,65.66,67.11a89,89,0,0,1,31.4-26A106,106,0,0,0,96,56,104.11,104.11,0,0,0,200,160a106,106,0,0,0,14.92-1.06A89,89,0,0,1,188.9,190.34Z"/></svg>',
"chat":'<svg viewBox="0 0 256 256" fill="currentColor" aria-hidden="true" focusable="false"><path d="M216,48H40A16,16,0,0,0,24,64V224a15.85,15.85,0,0,0,9.24,14.5A16.13,16.13,0,0,0,40,240a15.89,15.89,0,0,0,10.25-3.78.69.69,0,0,0,.13-.11L82.5,208H216a16,16,0,0,0,16-16V64A16,16,0,0,0,216,48ZM40,224h0ZM216,192H82.5a16,16,0,0,0-10.3,3.75l-.12.11L40,224V64H216Z"/></svg>',
"menu":'<svg viewBox="0 0 256 256" fill="currentColor" aria-hidden="true" focusable="false"><path d="M224,128a8,8,0,0,1-8,8H40a8,8,0,0,1,0-16H216A8,8,0,0,1,224,128ZM40,72H216a8,8,0,0,0,0-16H40a8,8,0,0,0,0,16ZM216,184H40a8,8,0,0,0,0,16H216a8,8,0,0,0,0-16Z"/></svg>',
}

NAV = [
    ("/#areas", "Áreas de práctica"),
    ("/#casos", "Casos"),
    ("/#metodo", "Cómo trabajo"),
    ("/sobre-mi/", "Trayectoria"),
    ("/#faq", "Preguntas frecuentes"),
    ("/herramientas-gratis/", "Herramientas gratis"),
    ("/#contacto", "Contacto"),
]

HERRAMIENTAS = ("/herramientas-gratis/", "Herramientas gratis")
SOBRE_MI = ("/sobre-mi/", "Trayectoria")

SERVICIOS = [
    ("/abogado-tributario-lima/",     "Abogado tributario en Lima"),
    ("/defensa-ante-sunat/",          "Defensa ante SUNAT"),
    ("/devolucion-de-impuestos/",     "Devolución de impuestos"),
    ("/defensa-sunafil/",             "Defensa ante SUNAFIL"),
    ("/derecho-societario/",          "Derecho societario"),
    ("/abogado-aduanero/",            "Abogado aduanero"),
    ("/servicios-contables-empresas/","Servicios contables para empresas"),
]

def head(title, desc, path, image="/assets/images/og-carlos-tolentino.jpg?v=20261231", extra=""):
    canon = SITE + path
    return f'''<!DOCTYPE html>
<html lang="es-PE" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large">
<meta name="author" content="Carlos Tolentino Béjar">
<link rel="canonical" href="{canon}">
<meta name="theme-color" content="#2e3a59" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#12161f" media="(prefers-color-scheme: dark)">

<meta property="og:type" content="website">
<meta property="og:locale" content="es_PE">
<meta property="og:site_name" content="Carlos Tolentino Béjar">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{SITE}{image}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Carlos Tolentino Béjar, abogado y contador público colegiado">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{SITE}{image}">

<link rel="icon" href="/assets/images/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/images/apple-touch-icon.png">
<link rel="manifest" href="/manifest.webmanifest">
<link rel="preload" href="/assets/fonts/source-serif-4-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/inter-tight-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/css/styles.css?v=20270101">
<script>
document.documentElement.classList.remove("no-js");
try{{var t=localStorage.getItem("ctb-theme");if(t==="dark"||t==="light"){{document.documentElement.setAttribute("data-theme",t);}}}}catch(e){{}}
</script>
{extra}</head>
<body>
<a class="skip" href="#contenido">Saltar al contenido</a>
'''

def header():
    links = "\n".join(f'        <a href="{h}">{t}</a>' for h, t in NAV)
    mlinks = "\n".join(f'    <a href="{h}">{t}</a>' for h, t in NAV)
    slinks = "\n".join(f'    <a href="{h}">{t}</a>' for h, t in SERVICIOS)
    return f'''<header class="nav">
  <div class="wrap nav-in">
    <a class="brand" href="/">
      <span class="mono" aria-hidden="true">CT</span>
      <span class="brand-name">Carlos Tolentino Béjar</span>
    </a>
    <nav class="nav-links" aria-label="Navegación principal">
{links}
    </nav>
    <button class="icon-btn theme-toggle" type="button" data-theme-toggle
            aria-label="Cambiar a modo oscuro" aria-pressed="false">
      {ICON["sun"]}
      {ICON["moon"]}
    </button>
    <a class="btn btn-primary btn-sm nav-cta" href="/#contacto">Solicitar evaluación</a>
    <button class="icon-btn menu-btn" type="button" data-menu-btn
            aria-label="Abrir menú" aria-expanded="false" aria-controls="menu-movil">
      {ICON["menu"]}
    </button>
  </div>
</header>
<!-- El panel va fuera del header: un ancestro con backdrop-filter crearía un bloque
     contenedor y el position:fixed dejaría de referirse al viewport. -->
<nav class="menu-panel" id="menu-movil" aria-label="Menú principal" hidden>
{mlinks}
{slinks}
  <div class="menu-cta">
    <a class="btn btn-primary" href="/#contacto">Solicitar evaluación de mi caso</a>
  </div>
</nav>
'''

def footer(revisado=True):
    rev = f'<p class="revisado">Contenido revisado por Carlos Tolentino Béjar, CAL 99302 y CCPL 47524. Última revisión: {REV_TXT}.</p>' if revisado else ""
    slinks = "\n".join(f'          <a href="{h}">{t}</a>' for h, t in SERVICIOS + [HERRAMIENTAS, SOBRE_MI])
    return f'''<footer>
  <div class="wrap">
    <div class="foot-grid">
      <div>
        <p class="name">Carlos Tolentino Béjar</p>
        <p>Abogado y Contador Público Colegiado</p>
        <p>CAL 99302 | CCPL 47524</p>
        <p>Gerente General de Estudio Tolentino S.A.C.</p>
      </div>
      <nav aria-label="Servicios">
{slinks}
      </nav>
      <div>
        <p><a href="mailto:{MAIL}">{MAIL}</a></p>
        <p><a href="tel:{TEL}">(+51)&nbsp;{TEL_TXT}</a></p>
        <p>Av. La Paz 1150, San Miguel, Lima</p>
        <p><a href="https://www.linkedin.com/in/carlos-tolentino-bejar-a5110a85/" rel="noopener">LinkedIn</a> ·
           <a href="https://www.facebook.com/profile.php?id=100063556713350" rel="noopener">Facebook</a></p>
        <p><a href="/politica-de-privacidad/">Política de privacidad</a></p>
      </div>
    </div>
    <p class="legal">La información de este sitio es referencial y de carácter general. No constituye asesoría legal,
      tributaria ni contable para un caso concreto, ni genera relación profesional. Cada situación debe evaluarse
      de manera individual. <span data-year-line>© <span data-year>2026</span> Carlos Tolentino Béjar.</span></p>
    {rev}
  </div>
</footer>

<div class="bottom-bar" role="group" aria-label="Contacto rápido">
  <a class="wa" href="https://wa.me/{WA}?text={WA_MSG}" target="_blank" rel="noopener">{ICON["wa"]} WhatsApp</a>
  <button class="form" type="button" data-sol-abrir>{ICON["chat"]} Asistente</button>
</div>

<script src="/assets/js/main.js?v=20261212c" defer></script>
<script>
/* El asistente se carga cuando la página ya terminó: no compite con la imagen principal. */
addEventListener("load", function () {{
  var cargar = function () {{
    var hoja = document.createElement("link");
    hoja.rel = "stylesheet";
    hoja.href = "/assets/css/asistente.css";
    hoja.onload = hoja.onerror = function () {{ import("/assets/js/asistente/index.js?v=20270101"); }};
    document.head.appendChild(hoja);
  }};
  "requestIdleCallback" in window ? requestIdleCallback(cargar, {{ timeout: 2000 }}) : setTimeout(cargar, 400);
}});
</script>
</body>
</html>
'''

def jsonld(*blocks):
    graph = {"@context": "https://schema.org", "@graph": list(blocks)}
    return '<script type="application/ld+json">\n' + json.dumps(graph, ensure_ascii=False, indent=1) + '\n</script>\n'

# ---------- nodos base del grafo ----------
PERSON_ID = SITE + "/#carlos-tolentino"
ORG_ID    = SITE + "/#estudio-tolentino"
SITE_ID   = SITE + "/#website"

def person():
    return {
        "@type": "Person",
        "@id": PERSON_ID,
        "name": "Carlos Tolentino Béjar",
        "givenName": "Carlos",
        "familyName": "Tolentino Béjar",
        "jobTitle": "Abogado y Contador Público Colegiado",
        "description": "Abogado (CAL 99302) y Contador Público Colegiado (CCPL 47524) en Lima, Perú. Defensa tributaria ante SUNAT y municipalidades, materia laboral ante SUNAFIL, societaria, civil, aduanera, penal económica, contable y financiera.",
        "url": SITE + "/",
        "image": SITE + "/assets/images/carlos-tolentino-800.jpg",
        "email": "mailto:" + MAIL,
        "telephone": TEL,
        "address": {"@type": "PostalAddress", "streetAddress": "Av. La Paz 1150",
                    "addressLocality": "San Miguel", "addressRegion": "Lima",
                    "addressCountry": "PE"},
        "worksFor": {"@id": ORG_ID},
        "alumniOf": [
            {"@type": "CollegeOrUniversity", "name": "CENTRUM PUCP"},
            {"@type": "CollegeOrUniversity", "name": "Universidad Nacional Mayor de San Marcos"},
            {"@type": "CollegeOrUniversity", "name": "Universidad Tecnológica del Perú"}
        ],
        "hasCredential": [
            {"@type": "EducationalOccupationalCredential", "credentialCategory": "Colegiatura",
             "name": "Abogado, Colegio de Abogados de Lima, matrícula 99302"},
            {"@type": "EducationalOccupationalCredential", "credentialCategory": "Colegiatura",
             "name": "Contador Público Colegiado, Colegio de Contadores Públicos de Lima, matrícula 47524"},
            {"@type": "EducationalOccupationalCredential", "credentialCategory": "Acreditación",
             "name": "Perito Contable Judicial"},
            {"@type": "EducationalOccupationalCredential", "credentialCategory": "Acreditación",
             "name": "Conciliador Extrajudicial"},
            {"@type": "EducationalOccupationalCredential", "credentialCategory": "Acreditación",
             "name": "Auditor Financiero"}
        ],
        "knowsAbout": ["Derecho tributario", "Procedimiento contencioso tributario",
                       "Fiscalización SUNAT", "Tributación municipal", "Derecho laboral",
                       "Inspección del trabajo SUNAFIL", "Derecho societario", "Derecho civil",
                       "Derecho aduanero", "Derecho penal económico", "Contabilidad",
                       "Auditoría financiera", "Peritaje contable", "Finanzas corporativas"],
        "knowsLanguage": "es",
        "areaServed": {"@type": "Country", "name": "Perú"},
        "sameAs": ["https://www.linkedin.com/in/carlos-tolentino-bejar-a5110a85/",
                   "https://www.facebook.com/profile.php?id=100063556713350",
                   "https://orcid.org/0009-0004-8553-0779"]
    }

def organization():
    return {
        "@type": "Organization",
        "@id": ORG_ID,
        "name": "Estudio Tolentino S.A.C.",
        "legalName": "Estudio Tolentino S.A.C.",
        "taxID": "20610995668",
        "founder": {"@id": PERSON_ID},
        "employee": {"@id": PERSON_ID},
        "address": {"@type": "PostalAddress", "streetAddress": "Av. La Paz 1150",
                    "addressLocality": "San Miguel", "addressRegion": "Lima", "addressCountry": "PE"},
        "email": "mailto:" + MAIL,
        "telephone": TEL,
        "areaServed": {"@type": "Country", "name": "Perú"}
    }

def website():
    return {"@type": "WebSite", "@id": SITE_ID, "url": SITE + "/",
            "name": "Carlos Tolentino Béjar",
            "inLanguage": "es-PE",
            "publisher": {"@id": PERSON_ID}}

def legalservice():
    return {
        "@type": ["LegalService", "AccountingService"],
        "@id": SITE + "/#servicio",
        "name": "Carlos Tolentino Béjar, abogado tributario y contador",
        "url": SITE + "/",
        "logo": SITE + "/assets/images/icon-512.png",
        "image": SITE + "/assets/images/og-carlos-tolentino.jpg?v=20261231",
        "email": "mailto:" + MAIL,
        "telephone": TEL,
        "founder": {"@id": PERSON_ID},
        "provider": {"@id": PERSON_ID},
        "parentOrganization": {"@id": ORG_ID},
        "address": {"@type": "PostalAddress", "streetAddress": "Av. La Paz 1150",
                    "addressLocality": "San Miguel", "addressRegion": "Lima", "addressCountry": "PE"},
        "areaServed": [{"@type": "City", "name": "Lima"}, {"@type": "Country", "name": "Perú"}],
        "knowsAbout": ["Defensa ante SUNAT", "Devolución de impuestos", "Defensa ante SUNAFIL",
                       "Derecho societario", "Derecho aduanero", "Servicios contables"],
        "sameAs": ["https://www.linkedin.com/in/carlos-tolentino-bejar-a5110a85/",
                   "https://www.facebook.com/profile.php?id=100063556713350"]
    }

def webpage(path, title, desc, breadcrumb_id=None, tipo="WebPage"):
    node = {"@type": tipo, "@id": SITE + path + "#webpage", "url": SITE + path,
            "name": title, "description": desc, "inLanguage": "es-PE",
            "isPartOf": {"@id": SITE_ID}, "about": {"@id": PERSON_ID},
            "dateModified": REV,
            "primaryImageOfPage": {"@type": "ImageObject",
                                   "url": SITE + "/assets/images/og-carlos-tolentino.jpg?v=20261231",
                                   "width": 1200, "height": 630}}
    if breadcrumb_id:
        node["breadcrumb"] = {"@id": breadcrumb_id}
    if tipo == "ProfilePage":
        node["mainEntity"] = {"@id": PERSON_ID}
    return node

def breadcrumb(path, name):
    return {"@type": "BreadcrumbList", "@id": SITE + path + "#breadcrumb",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Inicio", "item": SITE + "/"},
                {"@type": "ListItem", "position": 2, "name": name, "item": SITE + path}]}

def faqpage(path, faqs):
    return {"@type": "FAQPage", "@id": SITE + path + "#faq",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a_text}}
                           for q, a_text, _ in faqs]}

def service_node(path, name, desc):
    return {"@type": "Service", "@id": SITE + path + "#service", "name": name,
            "description": desc, "serviceType": name,
            "provider": {"@id": PERSON_ID},
            "areaServed": [{"@type": "City", "name": "Lima"}, {"@type": "Country", "name": "Perú"}],
            "url": SITE + path}

def faq_html(faqs):
    out = ['<div class="faq-list">']
    for q, _, html in faqs:
        out.append(f'''  <details class="faq-item">
    <summary><h3>{q}</h3></summary>
    <div class="answer">
{html}
    </div>
  </details>''')
    out.append("</div>")
    return "\n".join(out)

def write(path, content):
    full = os.path.join(".", path.lstrip("/"))
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with io.open(full, "w", encoding="utf-8") as f:
        f.write(content)
    print("escrito:", path, len(content), "bytes")

# =====================================================================
#  TRAYECTORIA (la usan la portada y /sobre-mi/)
# =====================================================================
HISTORIA = """        <p>Nací en Chilca, un distrito pequeño al sur de Lima, y de niño trabajé en un mercado mientras
          estudiaba en un colegio público. No heredé una carrera ni un despacho: los construí estudiando
          de noche, trabajando de día y sosteniendo cada paso con disciplina.</p>
        <p>Soy Contador Público desde 2013 y Abogado desde 2023. Culminé los estudios de maestría
          en Política y Gestión Tributaria en la UNMSM y curso un MBA en CENTRUM PUCP. Además, me acredité
          como Perito Contable Judicial, Auditor Financiero y Conciliador Extrajudicial. Desde 2013 ejerzo
          de forma continua.</p>
        <p>Ese origen define mi forma de trabajar: hablo claro, acompaño al cliente en cada etapa del caso
          y entiendo de verdad la realidad de la empresa peruana, sobre todo la de la micro y pequeña
          empresa que sostiene a una familia entera.</p>
"""

EJERCICIO = ("Desde 2013","Ejercicio profesional continuo en asesoría tributaria, contable y financiera.")
MAESTRIA  = ("2014 a 2016","Egresado de la Maestría en Política y Gestión Tributaria, mención Auditoría Tributaria, UNMSM.")
CONTADOR  = ("2013","Contador Público.")
ABOGADO   = ("2023","Abogado por la Universidad Tecnológica del Perú. Colegiatura CAL 99302.")
MBA       = ("Desde 2025","MBA en curso, CENTRUM PUCP.")
CARGOS    = ("Actualidad","Gerente General de Estudio Tolentino S.A.C. y director del Instituto Peruano de Derecho y Gestión Empresarial.")
HITOS     = [(EJERCICIO[0], "Contador Público. " + EJERCICIO[1]), MAESTRIA, ABOGADO, MBA, CARGOS]

def lista_hitos(hitos):
    return "\n".join(f'          <li><b>{a}</b> <span>{b}</span></li>' for a,b in hitos)

# =====================================================================
#  PORTADA
# =====================================================================
FAQ_HOME = [
 ("¿Qué hace un abogado tributario y cuándo conviene contratarlo?",
  "Un abogado tributario defiende al contribuyente frente a la administración tributaria: responde requerimientos de fiscalización, presenta reclamaciones y apelaciones, y solicita devoluciones. Conviene contratarlo apenas llega la primera notificación, porque los plazos del procedimiento son cortos, se cuentan en días hábiles y no se prorrogan por desconocimiento.",
  """      <p>Un abogado tributario defiende al contribuyente frente a la administración tributaria: responde requerimientos de fiscalización, presenta reclamaciones y apelaciones, y solicita devoluciones. Conviene contratarlo apenas llega la primera notificación, no cuando ya venció el plazo.</p>
      <p>Los plazos del procedimiento tributario se cuentan en días hábiles y no se prorrogan por desconocimiento. Actuar tarde suele reducir las alternativas de defensa a las más costosas.</p>"""),

 ("¿Qué debo hacer si SUNAT me notificó el inicio de una fiscalización?",
  "Lo primero es revisar la carta de presentación y el primer requerimiento para identificar los tributos, los periodos y el plazo otorgado. Después se organiza la documentación que sustenta las operaciones observadas y se responde por escrito dentro del plazo. No conviene entregar información sin revisarla antes ni dejar vencer el requerimiento.",
  """      <p>Lo primero es leer la carta de presentación y el primer requerimiento para identificar tres cosas: qué tributos revisan, qué periodos comprenden y qué plazo otorgan.</p>
      <p>Con eso claro, el trabajo es ordenar el sustento de las operaciones observadas (comprobantes, contratos, bancarización, registros contables, evidencia de la prestación efectiva) y responder por escrito dentro del plazo.</p>
      <ul>
        <li>No entregues documentación sin revisarla previamente.</li>
        <li>No dejes vencer un requerimiento: el cierre del requerimiento fija la posición del contribuyente.</li>
        <li>Solicita prórroga con anticipación cuando el volumen de información lo justifique.</li>
      </ul>
      <p>Puedes revisar el marco del procedimiento en el portal de <a href="https://www.sunat.gob.pe/" target="_blank" rel="noopener">SUNAT</a>.</p>"""),

 ("¿Cuánto tiempo tengo para reclamar una resolución de SUNAT?",
  "El plazo general para reclamar una resolución de determinación, una resolución de multa o una orden de pago es de veinte días hábiles contados desde el día siguiente de la notificación, conforme al Código Tributario. Vencido ese plazo la reclamación aún puede presentarse, pero se exige el pago previo de la deuda reclamada. La apelación ante el Tribunal Fiscal se presenta dentro de los quince días hábiles siguientes a la notificación de la resolución que resuelve la reclamación.",
  """      <p>El plazo general para reclamar una resolución de determinación, una resolución de multa o una orden de pago es de <strong>veinte días hábiles</strong> contados desde el día siguiente de la notificación, conforme al Código Tributario.</p>
      <p>Vencido ese plazo la reclamación todavía puede presentarse, pero se exige acreditar el pago previo de la deuda reclamada, lo que encarece la defensa. La apelación ante el <a href="https://www.mef.gob.pe/es/tribunal-fiscal" target="_blank" rel="noopener">Tribunal Fiscal</a> se presenta dentro de los <strong>quince días hábiles</strong> siguientes a la notificación de la resolución que resuelve la reclamación.</p>
      <p>Verifica siempre el plazo indicado en el propio acto notificado, porque existen supuestos con plazos distintos.</p>"""),

 ("¿Se pueden recuperar impuestos pagados de más?",
  "Sí. Los pagos indebidos o en exceso, el saldo no aplicado del ITAN, las percepciones y retenciones del IGV no aplicadas y otros saldos a favor pueden solicitarse en devolución ante SUNAT. La solicitud se presenta con el formulario que corresponde y la administración cuenta con un plazo legal para resolver, durante el cual suele requerir el sustento contable de lo solicitado.",
  """      <p>Sí. Los pagos indebidos o en exceso, el saldo no aplicado del ITAN, las percepciones y retenciones del IGV no aplicadas y otros saldos a favor pueden solicitarse en devolución ante SUNAT.</p>
      <p>La solicitud se presenta con el formulario que corresponde a cada concepto y la administración cuenta con un plazo legal para resolver, durante el cual normalmente requiere el sustento contable de lo solicitado. Ahí es donde se define el resultado: una solicitud sin sustento ordenado termina en denegatoria.</p>
      <p>Más detalle en <a href="/devolucion-de-impuestos/">devolución de impuestos</a>.</p>"""),

 ("¿Qué ventaja tiene que el abogado sea además contador?",
  "En materia tributaria, laboral y societaria la discusión casi siempre es contable antes que jurídica: el reparo nace de un registro, de una conciliación o de un comprobante. Un profesional con ambas formaciones lee el papel de trabajo del auditor y construye el argumento legal sobre el mismo dato, sin necesidad de intermediarios entre el estudio y la contabilidad de la empresa.",
  """      <p>En materia tributaria, laboral y societaria la discusión casi siempre es contable antes que jurídica: el reparo nace de un registro, de una conciliación o de un comprobante.</p>
      <p>Un profesional con ambas formaciones lee el papel de trabajo del auditor y construye el argumento legal sobre el mismo dato, sin intermediarios entre el estudio y la contabilidad de la empresa. Eso acorta tiempos y evita defensas jurídicamente correctas pero contablemente insostenibles.</p>"""),

 ("¿Atiende empresas fuera de Lima?",
  "Sí. La atención es presencial en Lima y remota a nivel nacional, con reuniones por videollamada, firma electrónica de documentos y presentaciones por mesa de partes virtual de las entidades. La ubicación del cliente no condiciona el servicio.",
  """      <p>Sí. La atención es presencial en Lima y remota a nivel nacional: reuniones por videollamada, intercambio de documentación digital y presentaciones por las mesas de partes virtuales de las entidades.</p>"""),

 ("¿Cuánto cuesta la primera consulta?",
  "El primer contacto de diez a quince minutos no tiene costo y sirve para entender el problema y determinar si hay algo real que aportar. Si el caso avanza, se envía una propuesta de honorarios por escrito con alcance y entregables antes de iniciar cualquier actuación.",
  """      <p>El primer contacto de diez a quince minutos no tiene costo. Sirve para entender el problema y decidir con honestidad si tengo algo real que aportar.</p>
      <p>Si el caso avanza, recibes una propuesta de honorarios por escrito, con alcance y entregables definidos, antes de iniciar cualquier actuación. Sin sorpresas posteriores.</p>"""),
]

def build_home():
    title = "Abogado y contador en Lima | Carlos Tolentino Béjar"
    desc  = ("Abogado y contador en Lima. Defensa ante SUNAT, SUNAFIL y municipalidades, "
             "asesoría societaria, contable y financiera para empresas.")
    ld = jsonld(person(), organization(), website(), legalservice(),
                webpage("/", title, desc), faqpage("/", FAQ_HOME))

    areas = [
      ("wide", "Tributaria, municipal y aduanera", "/defensa-ante-sunat/",
       "El núcleo de mi práctica. Defensa técnica frente a SUNAT y a las municipalidades en todas las etapas del procedimiento, con sustento contable propio.",
       ["Fiscalización parcial y definitiva",
        "Reclamación y apelación ante el Tribunal Fiscal",
        "Devolución de saldos a favor, ITAN, percepciones y retenciones",
        "Pagos indebidos o en exceso",
        "Ingreso como recaudación de fondos de detracciones",
        "Arbitrios, impuesto predial y cobranza coactiva municipal",
        "Drawback y materia aduanera"]),
      ("", "Laboral y SUNAFIL", "/defensa-sunafil/",
       "Prevención y defensa en el régimen laboral privado.",
       ["Inspecciones y actas de infracción de SUNAFIL",
        "Demandas y contestaciones bajo la Nueva Ley Procesal del Trabajo",
        "Liquidación de beneficios sociales y CTS",
        "Contratos, planillas y régimen MYPE"]),
      ("", "Societaria y corporativa", "/derecho-societario/",
       "Vida de la sociedad, desde la constitución hasta el cierre.",
       ["Constitución de empresas y otorgamiento de poderes",
        "Actas de junta general y de directorio",
        "Reorganización societaria y holdings familiares",
        "Disolución, liquidación y baja de RUC"]),
      ("", "Civil e inmobiliaria", "",
       "Contratos y patrimonio, con la vista puesta en el registro.",
       ["Compraventa y arrendamiento de inmuebles",
        "Saneamiento e inscripción ante SUNARP",
        "Cancelación de hipotecas y cargas",
        "Conciliación extrajudicial"]),
      ("", "Contable, financiera y penal económica", "/servicios-contables-empresas/",
       "Donde el número y el derecho se cruzan.",
       ["Estados financieros, auditoría y peritaje contable",
        "Outsourcing contable y de planillas",
        "Estructuración y modelamiento financiero",
        "Delitos tributarios y defensa de personas jurídicas"]),
    ]
    area_html = []
    for cls, h3, link, p, items in areas:
        lis = "\n".join(f"            <li>{i}</li>" for i in items)
        more = (f'\n            <a class="more" href="{link}">Ver esta área en detalle {ICON["arrow"]}</a>'
                if link else "")
        if cls == "wide":
            area_html.append(f'''        <article class="area wide rv">
          <div>
            <h3>{h3}</h3>
            <p>{p}</p>{more}
          </div>
          <ul>
{lis}
          </ul>
        </article>''')
        else:
            area_html.append(f'''        <article class="area rv">
          <h3>{h3}</h3>
          <p>{p}</p>
          <ul>
{lis}
          </ul>{more}
        </article>''')

    casos = [
      ("01", "Ingreso como recaudación de fondos de detracciones", "Empresa de servicios, Lima",
       "SUNAT dispuso el ingreso como recaudación de los fondos de la cuenta de detracciones por inconsistencias imputadas al contribuyente. Se interpuso reclamación acreditando el cumplimiento de las obligaciones formales y desvirtuando cada causal invocada en la resolución."),
      ("02", "Devolución del saldo no aplicado de ITAN", "Empresa industrial",
       "Solicitud de devolución del ITAN no aplicado contra el Impuesto a la Renta del ejercicio, con reconstrucción del sustento contable, conciliación de pagos y respuesta a los requerimientos de la administración durante la verificación."),
      ("03", "Devolución de pago indebido o en exceso", "Empresa de servicios especializados",
       "Detección de aportes pagados sin obligación legal, cuantificación del importe por periodo y presentación de la solicitud de devolución con el sustento de planillas y declaraciones rectificatorias correspondientes."),
      ("04", "Disolución y liquidación de sociedad con pasivos contingentes", "Sociedad anónima cerrada",
       "Diseño del proceso de cierre ordenado: acuerdo de junta, nombramiento del liquidador, balance de liquidación, tratamiento de las contingencias tributarias pendientes, distribución del remanente y baja registral."),
    ]
    casos_html = "\n".join(f'''        <article class="caso rv">
          <p class="num">{n}</p>
          <h3>{t}</h3>
          <div>
            <p class="kicker">{k}</p>
            <p>{d}</p>
            <!-- Para publicar el desenlace, añade aquí:
                 <p class="resultado"><strong>Resultado:</strong> ...</p>
                 Publica solo resultados que puedas sustentar con la resolución en la mano. -->
          </div>
        </article>''' for n, t, k, d in casos)

    pasos = [("01","Primer contacto","De diez a quince minutos sin costo para entender el problema y decidir si tengo algo real que aportar."),
             ("02","Diagnóstico","Revisión de la documentación, identificación de plazos y evaluación honesta del riesgo."),
             ("03","Propuesta escrita","Alcance, entregables y honorarios por escrito antes de iniciar cualquier actuación."),
             ("04","Ejecución","Llevo el caso con reportes de avance y aviso oportuno de cada vencimiento.")]
    pasos_html = "\n".join(f'''        <div class="paso rv">
          <span class="n">{n}</span>
          <h3>{t}</h3>
          <p>{d}</p>
        </div>''' for n,t,d in pasos)

    hitos_html = lista_hitos(HITOS)

    materias = ["Tributaria y defensa ante SUNAT","Tributos municipales","Devolución de impuestos",
                "Laboral y SUNAFIL","Societaria y corporativa","Civil e inmobiliaria",
                "Aduanera y drawback","Contable y financiera","Penal económica","Otra materia"]
    opts = "\n".join(f"              <option>{m}</option>" for m in materias)

    body = f'''{header()}
<main id="contenido">

  <!-- ============ HERO ============ -->
  <section class="hero">
    <div class="wrap hero-grid">
      <div class="hero-text">
        <p class="eyebrow">Abogado y Contador Público Colegiado en Lima</p>
        <h1>Abogado tributario y contador para empresas en Lima</h1>
        <p class="lead">Defensa estratégica frente a SUNAT, SUNAFIL, municipalidades y el Poder Judicial,
          integrando análisis jurídico, contable y financiero.</p>
        <div class="hero-cta">
          <a class="btn btn-primary" href="#contacto">Solicitar evaluación de mi caso {ICON["arrow"]}</a>
          <a class="btn btn-ghost" href="#casos">Ver casos representativos</a>
        </div>
        <p class="trust">{ICON["check"]} Primer contacto de 10 a 15 minutos sin costo. Respondo dentro de las 24 horas hábiles.</p>
      </div>
      <div class="portrait">
        <picture>
          <source type="image/avif" srcset="/assets/images/carlos-tolentino-400.avif 400w, /assets/images/carlos-tolentino-560.avif 560w, /assets/images/carlos-tolentino-800.avif 800w, /assets/images/carlos-tolentino-1120.avif 1120w" sizes="(min-width:900px) 430px, 340px">
          <source type="image/webp" srcset="/assets/images/carlos-tolentino-400.webp 400w, /assets/images/carlos-tolentino-560.webp 560w, /assets/images/carlos-tolentino-800.webp 800w, /assets/images/carlos-tolentino-1120.webp 1120w" sizes="(min-width:900px) 430px, 340px">
          <img src="/assets/images/carlos-tolentino-800.jpg"
               srcset="/assets/images/carlos-tolentino-400.jpg 400w, /assets/images/carlos-tolentino-560.jpg 560w, /assets/images/carlos-tolentino-800.jpg 800w, /assets/images/carlos-tolentino-1120.jpg 1120w"
               sizes="(min-width:900px) 430px, 340px"
               width="1122" height="1402" fetchpriority="high" decoding="async"
               alt="Carlos Tolentino Béjar, abogado y contador público colegiado, en su oficina en Lima">
        </picture>
      </div>
    </div>
  </section>

  <!-- ============ CREDENCIALES ============ -->
  <div class="creds">
    <div class="wrap">
      <h2 class="visually-hidden">Credenciales y acreditaciones</h2>
      <ul>
        <li><b>CAL 99302</b> Colegio de Abogados de Lima</li>
        <li><b>CCPL 47524</b> Colegio de Contadores Públicos de Lima</li>
        <li><b>MBA en curso</b> CENTRUM PUCP</li>
        <li><b>Egresado de maestría</b> Política y Gestión Tributaria, UNMSM</li>
        <li><b>Perito Contable Judicial</b></li>
        <li><b>Auditor Financiero</b></li>
        <li><b>Conciliador Extrajudicial</b></li>
      </ul>
    </div>
  </div>

  <!-- ============ ÁREAS ============ -->
  <section class="areas" id="areas">
    <div class="wrap">
      <div class="rv intro">
        <hr class="rule">
        <h2 class="h2">Áreas de práctica</h2>
        <p class="lead">Materias en las que asumo casos, de forma directa y con
          responsabilidad personal sobre el expediente. La combinación de formación jurídica, contable,
          tributaria y financiera es lo que permite discutir el reparo y el registro que lo origina en un
          mismo escrito.</p>
      </div>
      <div class="area-grid">
{chr(10).join(area_html)}
      </div>
    </div>
  </section>

  <!-- ============ CASOS ============ -->
  <section id="casos">
    <div class="wrap">
      <div class="rv intro">
        <hr class="rule">
        <h2 class="h2">Casos representativos</h2>
        <p class="lead">Una muestra del tipo de expedientes que llevo.
          Los datos de los clientes se mantienen en reserva.</p>
      </div>
      <div class="casos-lista">
{casos_html}
      </div>
      <p class="aviso">Casos referenciales. Cada situación se evalúa de manera individual y los resultados
        dependen de las circunstancias particulares de cada expediente. No se publican resultados que no
        puedan sustentarse documentalmente.</p>
    </div>
  </section>

  <!-- ============ MÉTODO ============ -->
  <section class="metodo" id="metodo">
    <div class="wrap">
      <div class="rv intro">
        <hr class="rule">
        <h2 class="h2">Cómo trabajo</h2>
        <p class="lead">Sin sorpresas en el honorario y sin promesas que el
          expediente no pueda sostener.</p>
      </div>
      <div class="pasos">
{pasos_html}
      </div>
    </div>
  </section>

  <!-- ============ TRAYECTORIA ============ -->
  <section id="trayectoria">
    <div class="wrap tray-grid">
      <div class="rv">
        <hr class="rule">
        <h2 class="h2">De trabajar en un mercado de niño a asesorar gerentes y directores de empresas</h2>
        <p class="quote">Sé lo que significa empezar de cero, porque así empecé yo.</p>
      </div>
      <div class="rv tray-texto">
{HISTORIA}        <ul class="hitos">
{hitos_html}
        </ul>
      </div>
      <p class="cierre rv">Ninguna empresa crece esquivando sus problemas. Crece cuando los enfrenta a
        tiempo, con información clara y con la decisión correcta.</p>
    </div>
  </section>

  <!-- ============ FAQ ============ -->
  <section class="faq" id="faq">
    <div class="wrap">
      <div class="rv intro">
        <hr class="rule">
        <h2 class="h2">Preguntas frecuentes</h2>
        <p class="lead">Respuestas directas a las consultas que recibo con más
          frecuencia. Si tu caso no encaja en ninguna, escríbeme y lo vemos.</p>
      </div>
{faq_html(FAQ_HOME)}
    </div>
  </section>

  <!-- ============ CONTACTO ============ -->
  <section class="contacto" id="contacto">
    <div class="wrap contacto-grid">
      <div class="rv">
        <hr class="rule">
        <h2 class="h2">Solicitar evaluación de mi caso</h2>
        <p class="lead">Cuéntame qué entidad interviene y qué plazo tienes.
          Respondo dentro de las 24 horas hábiles. Atención presencial en Lima y remota a nivel nacional.</p>

        <div class="datos">
          <a class="dato" href="https://wa.me/{WA}?text={WA_MSG}" target="_blank" rel="noopener">
            {ICON["wa"]}
            <span><span class="k">WhatsApp y teléfono</span><span class="v">(+51)&nbsp;{TEL_TXT}</span></span>
          </a>
          <a class="dato" href="mailto:{MAIL}">
            {ICON["mail"]}
            <span><span class="k">Correo</span><span class="v">{MAIL}</span></span>
          </a>
          <div class="dato">
            {ICON["pin"]}
            <span><span class="k">Oficina</span><span class="v">Av. La Paz 1150, San Miguel, Lima</span></span>
          </div>
        </div>

        <div class="social">
          <a href="https://www.linkedin.com/in/carlos-tolentino-bejar-a5110a85/" target="_blank" rel="noopener" aria-label="Perfil de LinkedIn de Carlos Tolentino Béjar">{ICON["in"]}</a>
          <a href="https://www.facebook.com/profile.php?id=100063556713350" target="_blank" rel="noopener" aria-label="Página de Facebook de Carlos Tolentino Béjar">{ICON["fb"]}</a>
        </div>
      </div>

      <form class="consulta" id="form-consulta" novalidate>
        <input type="hidden" name="access_key" value="{ACCESS_KEY}">
        <input type="hidden" name="subject" value="Nueva consulta desde carlostolentino.pe">
        <input type="hidden" name="from_name" value="Web Carlos Tolentino">
        <div class="hp" aria-hidden="true">
          <label for="botcheck">No completar</label>
          <input id="botcheck" type="text" name="botcheck" tabindex="-1" autocomplete="off">
        </div>

        <div class="field">
          <label for="nombre">Nombre y apellidos</label>
          <input id="nombre" name="nombre" type="text" autocomplete="name" required aria-describedby="err-nombre">
          <span class="err" id="err-nombre">Indica tu nombre.</span>
        </div>

        <div class="field">
          <label for="contacto-medio">Teléfono o correo</label>
          <input id="contacto-medio" name="contacto" type="text" autocomplete="email" required
                 placeholder="Un solo dato basta" aria-describedby="err-contacto hint-contacto">
          <span class="hint" id="hint-contacto">Con un medio de contacto es suficiente.</span>
          <span class="err" id="err-contacto">Indica un teléfono o un correo.</span>
        </div>

        <fieldset class="field">
          <legend>¿Por dónde prefieres que te responda?</legend>
          <div class="canal">
            <label><input type="radio" name="canal" value="WhatsApp" checked> WhatsApp</label>
            <label><input type="radio" name="canal" value="Correo"> Correo</label>
          </div>
        </fieldset>

        <div class="field">
          <label for="materia">Materia de la consulta</label>
          <select id="materia" name="materia" required aria-describedby="err-materia">
            <option value="">Selecciona una materia</option>
{opts}
          </select>
          <span class="err" id="err-materia">Selecciona la materia.</span>
        </div>

        <div class="field">
          <label for="mensaje">Describe brevemente tu caso</label>
          <textarea id="mensaje" name="mensaje" required aria-describedby="err-mensaje"
                    placeholder="Entidad involucrada, plazos pendientes y qué necesitas resolver."></textarea>
          <span class="err" id="err-mensaje">Cuéntame brevemente el caso.</span>
        </div>

        <div class="consent-wrap">
          <label class="consent">
            <input id="consent" name="consentimiento" type="checkbox" value="Sí" required aria-describedby="err-consent">
            <span>Autorizo el tratamiento de mis datos personales para responder esta consulta, conforme a la
              Ley 29733 y a la <a href="/politica-de-privacidad/">política de privacidad</a>.</span>
          </label>
          <span class="err" id="err-consent">Necesito tu autorización para responder.</span>
        </div>

        <button class="btn btn-primary" type="submit">Enviar consulta</button>
        <p class="form-msg" id="form-msg" role="status" aria-live="polite"></p>
      </form>
    </div>
  </section>
</main>
'''
    write("/index.html", head(title, desc, "/", extra=ld) + body + footer())

# =====================================================================
#  PÁGINAS DE SERVICIO
# =====================================================================
def build_service(p):
    path = p["slug"]
    ld = jsonld(person(), organization(), website(),
                webpage(path, p["title"], p["desc"], SITE + path + "#breadcrumb"),
                breadcrumb(path, p["crumb"]),
                service_node(path, p["service_name"], p["service_desc"]),
                faqpage(path, p["faqs"]))

    secciones = "\n".join(
        f'      <h2>{h2}</h2>\n{html}' for h2, html in p["secciones"])

    rel = "\n".join(
        f'        <li><a href="{s}">{t} {ICON["arrow"]}</a></li>'
        for s, t in p["relacionados"])

    dest = (f'      <div class="destacado">{p["destacado"]}</div>\n' if p.get("destacado") else "")

    body = f'''{header()}
<main id="contenido">
  <section class="page-hero">
    <div class="wrap">
      <nav class="crumbs" aria-label="Ruta de navegación">
        <a href="/">Inicio</a><span aria-hidden="true">/</span>{p["crumb"]}
      </nav>
      <h1>{p["h1"]}</h1>
      <p class="lead">{p["lead"]}</p>
      <a class="btn btn-primary" href="/#contacto">Solicitar evaluación de mi caso {ICON["arrow"]}</a>
    </div>
  </section>

  <section>
    <div class="wrap">
      <div class="prosa">
{secciones}
{dest}      </div>
    </div>
  </section>

  <section class="faq">
    <div class="wrap">
      <hr class="rule">
      <h2 class="h2">Preguntas frecuentes sobre {p["faq_tema"]}</h2>
{faq_html(p["faqs"])}
    </div>
  </section>

  <section class="cta-band">
    <div class="wrap">
      <h2>{p["cta_title"]}</h2>
      <p>{p["cta_text"]}</p>
      <div class="acciones">
        <a class="btn btn-primary" href="/#contacto">Enviar mi consulta</a>
        <a class="btn btn-ghost" href="https://wa.me/{WA}?text={WA_MSG}" target="_blank" rel="noopener">Escribir por WhatsApp</a>
      </div>
    </div>
  </section>

  <section>
    <div class="wrap">
      <hr class="rule">
      <h2 class="h2">Otras materias que atiendo</h2>
      <ul class="rel">
{rel}
      </ul>
    </div>
  </section>
</main>
'''
    write(path + "index.html", head(p["title"], p["desc"], path, extra=ld) + body + footer())


def rels(exclude):
    return [(s, t) for s, t in SERVICIOS if s != exclude][:6]


PAGES = []

# ---------------------------------------------------------------- 1
# Visión general de la asesoría tributaria. El procedimiento ante SUNAT (fiscalización, reclamación,
# apelación, coactiva, detracciones y plazos) va solo en /defensa-ante-sunat/.
PAGES.append(dict(
 slug="/abogado-tributario-lima/",
 crumb="Abogado tributario en Lima",
 title="Abogado tributario en Lima | Carlos Tolentino Béjar",
 desc="Abogado tributario en Lima para empresas y personas: planeamiento, consultoría, revisión preventiva y tributos municipales. Cuándo conviene buscar asesoría.",
 h1="Abogado tributario en Lima para empresas y personas",
 lead="Asesoría tributaria antes, durante y después de cada decisión: planeamiento, consultoría, revisión de contingencias y tributos municipales, con sustento contable propio.",
 service_name="Asesoría tributaria",
 service_desc="Planeamiento tributario, consultoría, revisión preventiva de contingencias y asesoría en tributos municipales para empresas y personas en el Perú.",
 faq_tema="asesoría tributaria",
 cta_title="¿Vas a tomar una decisión con efecto tributario?",
 cta_text="Cuéntame qué operación estás evaluando o qué duda tienes, y te digo con franqueza si necesitas asesoría y qué alcance tendría.",
 destacado="La ventaja de trabajar con un abogado que además es contador público colegiado es concreta: una decisión tributaria se diseña con la norma, pero se sostiene con el registro contable. Reviso ambas cosas a la vez.",
 relacionados=rels("/abogado-tributario-lima/"),
 secciones=[
  ("Cuándo necesitas un abogado tributario",
   """      <p>La mayoría de contribuyentes busca un abogado tributario cuando ya tiene un problema. Conviene
      hacerlo antes, en momentos como estos:</p>
      <ul>
        <li>Vas a constituir una empresa, cambiar de régimen tributario o iniciar una nueva línea de negocio.</li>
        <li>Vas a comprar, vender, fusionar o cerrar una empresa, o a transferir un inmueble.</li>
        <li>Vas a firmar un contrato de monto importante y no tienes claro su efecto en el IGV o en el
        Impuesto a la Renta.</li>
        <li>Quieres saber qué contingencias arrastra tu empresa antes de que las encuentre la administración.</li>
        <li>La municipalidad te reclama arbitrios o impuesto predial de periodos antiguos.</li>
        <li>Recibiste una carta, un requerimiento o una resolución de SUNAT.</li>
      </ul>"""),
  ("Planeamiento tributario",
   """      <p>Planificar es elegir, entre las alternativas que la ley permite, la que mejor se ajusta a la
      realidad del negocio. El trabajo consiste en:</p>
      <ul>
        <li><strong>Régimen y estructura.</strong> Qué régimen corresponde a la empresa y cómo organizar sus
        operaciones.</li>
        <li><strong>Operaciones puntuales.</strong> Efecto tributario de una compraventa, un préstamo entre
        vinculadas, un reparto de utilidades o una reorganización societaria, antes de ejecutarla.</li>
        <li><strong>Sustento desde el inicio.</strong> Qué contratos, comprobantes y registros deben existir
        para que la decisión pueda defenderse después.</li>
      </ul>
      <p>Una estructura que solo existe en el papel no es planeamiento. Si la operación no tiene una razón
      de negocio real, lo digo antes de empezar.</p>"""),
  ("Consultoría y revisión preventiva",
   """      <p>Para la empresa que ya opera y necesita respuestas concretas:</p>
      <ul>
        <li><strong>Absolución de consultas.</strong> Opinión escrita, con base legal, sobre el tratamiento de
        una operación.</li>
        <li><strong>Revisión de contingencias.</strong> Contraste entre lo declarado, lo registrado y lo
        bancarizado, para corregir a tiempo lo que pueda corregirse.</li>
        <li><strong>Revisión de contratos.</strong> Cláusulas tributarias, forma de pago y documentación de
        respaldo.</li>
        <li><strong>Saldos a favor.</strong> Identificación de importes recuperables, que se tramitan como
        <a href="/devolucion-de-impuestos/">devolución de impuestos</a>.</li>
      </ul>"""),
  ("Tributos municipales",
   """      <p>Los arbitrios y el impuesto predial se rigen por reglas propias, distintas de las que aplica
      SUNAT. En esta materia reviso:</p>
      <ul>
        <li>La ordenanza que sustenta el cobro de los arbitrios.</li>
        <li>La base con la que se calculó el impuesto predial y la declaración del predio.</li>
        <li>La prescripción de los periodos antiguos y la validez de las notificaciones.</li>
        <li>La cobranza coactiva municipal y la exigibilidad de la deuda.</li>
      </ul>"""),
  ("Si ya recibiste una notificación de SUNAT",
   """      <p>En ese caso lo urgente es el plazo. Las etapas del procedimiento, los plazos para reclamar y
      apelar, la cobranza coactiva y el ingreso como recaudación de las detracciones están explicados en la
      página de <a href="/defensa-ante-sunat/">defensa ante SUNAT</a>.</p>"""),
  ("Cómo trabajo una asesoría tributaria",
   """      <ol>
        <li><strong>Entender la operación.</strong> Qué quieres hacer, con quién, por cuánto y en qué fecha.</li>
        <li><strong>Revisar el sustento.</strong> Contratos, comprobantes, registros y declaraciones
        vinculadas.</li>
        <li><strong>Comparar escenarios.</strong> Costo y riesgo de cada alternativa, con los números a la
        vista.</li>
        <li><strong>Entregar una recomendación.</strong> Por escrito, con su base legal y con los pasos que
        siguen.</li>
      </ol>"""),
 ],
 faqs=[
  ("¿Cuánto cuesta contratar a un abogado tributario en Lima?",
   "No existe una tarifa única: el honorario depende de la complejidad del caso, del monto en discusión y de la etapa en que se encuentra. Después del primer contacto sin costo se envía una propuesta escrita con alcance, entregables y honorario cerrado antes de iniciar cualquier actuación.",
   """      <p>No existe una tarifa única. El honorario depende de la complejidad, del monto en discusión y de la etapa procesal en que llega el caso.</p>
      <p>Después del primer contacto de diez a quince minutos sin costo, recibes una propuesta escrita con alcance, entregables y honorario definido antes de iniciar cualquier actuación.</p>"""),
  ("¿Qué diferencia hay entre un abogado tributario y un contador?",
   "El contador registra las operaciones, prepara los estados financieros y presenta las declaraciones. El abogado tributario interpreta la norma, evalúa el riesgo legal de cada decisión y asume la defensa cuando hay una controversia. Ambas funciones se complementan, porque la posición legal necesita sustento contable.",
   """      <p>El contador registra las operaciones, prepara los estados financieros y presenta las declaraciones. El abogado tributario interpreta la norma, evalúa el riesgo legal de cada decisión y asume la defensa cuando hay una controversia.</p>
      <p>Ambas funciones se complementan, porque la posición legal necesita sustento contable. En mi caso, ejerzo las dos profesiones. Si lo que buscas es llevar la contabilidad, revisa los <a href="/servicios-contables-empresas/">servicios contables para empresas</a>.</p>"""),
  ("¿Atiende casos tributarios contra municipalidades?",
   "Sí. Los procedimientos por arbitrios, impuesto predial y cobranza coactiva municipal siguen reglas propias y suelen involucrar periodos antiguos donde la prescripción es una defensa central. Se revisa la validez de las notificaciones, la ordenanza que sustenta el tributo y la exigibilidad de la deuda.",
   """      <p>Sí. Los procedimientos por arbitrios, impuesto predial y cobranza coactiva municipal siguen reglas propias.</p>
      <p>Suelen involucrar periodos antiguos, de modo que la prescripción es con frecuencia una defensa central. También se revisa la validez de las notificaciones, la ordenanza que sustenta el tributo y la exigibilidad efectiva de la deuda.</p>"""),
 ]))

# ---------------------------------------------------------------- 2
PAGES.append(dict(
 slug="/defensa-ante-sunat/",
 crumb="Defensa ante SUNAT",
 title="Defensa ante SUNAT y Tribunal Fiscal | Carlos Tolentino Béjar",
 desc="Defensa ante fiscalizaciones de SUNAT, reclamaciones, apelaciones ante el Tribunal Fiscal, cobranza coactiva e ingreso como recaudación de detracciones.",
 h1="Defensa ante SUNAT en fiscalización, reclamación y apelación",
 lead="Desde la respuesta al primer requerimiento hasta la apelación ante el Tribunal Fiscal, con la argumentación jurídica construida sobre el sustento contable de la operación observada.",
 service_name="Defensa ante fiscalizaciones y procedimientos de SUNAT",
 service_desc="Asistencia al contribuyente en procedimientos de fiscalización, procedimiento contencioso tributario y cobranza coactiva ante la SUNAT.",
 faq_tema="la defensa ante SUNAT",
 cta_title="Cuéntame qué te notificaron y en qué fecha",
 cta_text="Con esos dos datos puedo decirte qué plazo te queda y qué alternativas reales existen. Sin compromiso y sin promesas que el expediente no pueda sostener.",
 destacado="Un principio que aplico sin excepción: si el reparo tiene fundamento, lo digo desde el primer día. Es preferible negociar el fraccionamiento de una deuda real que gastar en una defensa que no va a prosperar.",
 relacionados=rels("/defensa-ante-sunat/"),
 secciones=[
  ("Etapas del procedimiento y qué se decide en cada una",
   """      <p>La discusión con SUNAT tiene etapas sucesivas y cada una define el margen de la siguiente:</p>
      <ul>
        <li><strong>Fiscalización.</strong> Se inicia con la carta de presentación y el primer
        requerimiento. Aquí se construye el expediente que luego revisarán todas las instancias.</li>
        <li><strong>Resultado del requerimiento y valores.</strong> La administración cierra los
        requerimientos y emite resoluciones de determinación y de multa.</li>
        <li><strong>Reclamación.</strong> Primera instancia administrativa, ante la propia SUNAT.</li>
        <li><strong>Apelación.</strong> Ante el Tribunal Fiscal, órgano resolutor adscrito al Ministerio
        de Economía y Finanzas.</li>
        <li><strong>Vía judicial.</strong> Demanda contencioso administrativa cuando la vía
        administrativa se agota sin solución.</li>
      </ul>"""),
  ("Plazos que no conviene dejar pasar",
   """      <p>El procedimiento tributario peruano funciona con plazos cortos contados en días hábiles. Los
      más relevantes, conforme al Código Tributario, son:</p>
      <ul>
        <li><strong>Reclamación:</strong> veinte días hábiles desde el día siguiente de la notificación
        de la resolución de determinación, la resolución de multa o la orden de pago. Vencido ese plazo
        la reclamación exige acreditar el pago previo de la deuda.</li>
        <li><strong>Apelación ante el Tribunal Fiscal:</strong> quince días hábiles desde la notificación
        de la resolución que resuelve la reclamación.</li>
        <li><strong>Solicitudes de devolución:</strong> la administración cuenta con un plazo legal para
        resolver, durante el cual normalmente requiere el sustento de lo solicitado.</li>
      </ul>
      <p>Verifica siempre el plazo indicado en el propio acto notificado: existen supuestos con plazos
      distintos y la fecha de notificación es la que manda. Puedes consultar el marco normativo en el
      portal de <a href="https://www.sunat.gob.pe/" target="_blank" rel="noopener">SUNAT</a> y la
      jurisprudencia administrativa en el <a href="https://www.mef.gob.pe/es/tribunal-fiscal" target="_blank" rel="noopener">Tribunal Fiscal</a>.</p>"""),
  ("Reparos más frecuentes y cómo se desvirtúan",
   """      <p>Los reparos que veo con mayor frecuencia en fiscalizaciones a empresas medianas y pequeñas:</p>
      <ul>
        <li><strong>Fehaciencia de las operaciones.</strong> La administración cuestiona que el servicio o
        la adquisición hayan existido realmente. Se responde con evidencia de la ejecución: contratos,
        entregables, comunicaciones, registros de ingreso, bancarización y trazabilidad del pago.</li>
        <li><strong>Causalidad del gasto.</strong> Se discute la vinculación del gasto con la generación
        de renta o el mantenimiento de la fuente. Se sustenta con la lógica del negocio y su documentación.</li>
        <li><strong>Uso del crédito fiscal del IGV.</strong> Requisitos formales y sustanciales del
        comprobante y del registro.</li>
        <li><strong>Diferencias en el registro contable.</strong> Conciliaciones entre lo declarado, lo
        registrado y lo bancarizado.</li>
        <li><strong>Infracciones formales.</strong> Régimen de gradualidad y subsanación oportuna.</li>
      </ul>"""),
  ("Ingreso como recaudación de fondos de detracciones",
   """      <p>Es una de las situaciones más críticas para la caja de una empresa: la administración dispone
      que los fondos de la cuenta de detracciones ingresen como recaudación, dejándolos indisponibles para
      el pago a proveedores.</p>
      <p>La defensa se construye acreditando el cumplimiento de las obligaciones formales imputadas y
      desvirtuando cada causal invocada en la resolución, causal por causal. También corresponde revisar
      la validez de las notificaciones previas que sustentan la medida.</p>"""),
  ("Cobranza coactiva y medidas cautelares",
   """      <p>Cuando la deuda se vuelve exigible, el ejecutor coactivo puede trabar embargos en forma de
      retención sobre cuentas bancarias, sobre bienes o sobre derechos de crédito.</p>
      <p>En esta etapa se revisan tres cosas: si la deuda es efectivamente exigible, si existe alguna
      causal de suspensión o conclusión del procedimiento, y si la deuda está prescrita. La prescripción
      es una defensa que se pierde por no invocarla a tiempo.</p>"""),
  ("Qué necesito para evaluar tu caso",
   """      <p>Para darte una opinión útil en el primer contacto necesito, como mínimo:</p>
      <ol>
        <li>El documento notificado, completo y con su constancia de notificación.</li>
        <li>La fecha exacta en que lo recibiste.</li>
        <li>Los periodos y tributos involucrados.</li>
        <li>Si ya presentaste algún escrito o descargo previo.</li>
      </ol>"""),
 ],
 faqs=[
  ("¿Qué pasa si dejo vencer el plazo para reclamar ante SUNAT?",
   "La reclamación presentada fuera del plazo de veinte días hábiles todavía es admisible, pero se exige acreditar el pago previo de la totalidad de la deuda reclamada actualizada. Además, la deuda se vuelve exigible y puede iniciarse la cobranza coactiva, con embargos sobre cuentas y bienes.",
   """      <p>La reclamación fuera del plazo de veinte días hábiles sigue siendo admisible, pero se exige acreditar el pago previo de la totalidad de la deuda reclamada actualizada. Para muchas empresas eso equivale a perder la posibilidad práctica de discutir.</p>
      <p>Además, la deuda se vuelve exigible y puede iniciarse la cobranza coactiva, con embargos sobre cuentas bancarias y bienes. Por eso el primer dato que pido siempre es la fecha de notificación.</p>"""),
  ("¿Puedo enfrentar solo una fiscalización de SUNAT?",
   "Legalmente sí, el contribuyente puede actuar por su cuenta. En la práctica el riesgo está en el sustento: la fiscalización se gana o se pierde por la calidad de la documentación presentada y por la forma en que se responde cada requerimiento, y esos escritos condicionan toda la discusión posterior.",
   """      <p>Legalmente sí: el contribuyente puede actuar por su cuenta. El riesgo está en otra parte.</p>
      <p>La fiscalización se define por la calidad del sustento presentado y por cómo se responde cada requerimiento. Lo que se declara y se entrega en esa etapa condiciona toda la discusión posterior en reclamación y apelación, y corregirlo después es mucho más caro que hacerlo bien la primera vez.</p>"""),
  ("¿SUNAT puede embargar mis cuentas sin avisar?",
   "Dentro del procedimiento de cobranza coactiva, una vez notificada la resolución de ejecución coactiva y vencido el plazo otorgado, el ejecutor puede trabar embargo en forma de retención sobre cuentas bancarias sin comunicación previa adicional. Existen además medidas cautelares previas en supuestos excepcionales previstos en el Código Tributario.",
   """      <p>Dentro del procedimiento de cobranza coactiva, una vez notificada la resolución de ejecución coactiva y vencido el plazo otorgado, el ejecutor puede trabar embargo en forma de retención sobre cuentas bancarias sin una comunicación previa adicional.</p>
      <p>El Código Tributario contempla además medidas cautelares previas para supuestos excepcionales, anteriores incluso a la exigibilidad de la deuda. Por eso conviene revisar la validez de cada notificación de la cadena: un vicio en la notificación puede sostener toda la defensa.</p>"""),
  ("¿Conviene rectificar una declaración durante la fiscalización?",
   "Depende del caso y es una decisión que debe evaluarse antes de presentarla, porque la rectificatoria puede reconocer el reparo y afectar la defensa posterior. En otros supuestos permite acceder al régimen de gradualidad y reducir sustancialmente la multa. La decisión se toma con el cálculo del costo de ambos escenarios sobre la mesa.",
   """      <p>Depende del caso, y es una decisión que se evalúa antes de presentarla, nunca después.</p>
      <p>Una rectificatoria puede implicar el reconocimiento del reparo y debilitar la defensa posterior. En otros supuestos permite acogerse al régimen de gradualidad y reducir sustancialmente la multa. La decisión correcta exige tener el cálculo de ambos escenarios sobre la mesa, y ese cálculo es contable antes que jurídico.</p>"""),
  ("¿Cuánto demora resolverse una reclamación o una apelación?",
   "El Código Tributario fija plazos de nueve meses para resolver la reclamación y de doce meses para la apelación ante el Tribunal Fiscal, contados desde la presentación del recurso. En la práctica esos plazos suelen excederse, y el vencimiento habilita al contribuyente a considerar denegado el recurso y acudir a la instancia siguiente.",
   """      <p>El Código Tributario fija plazos de nueve meses para resolver la reclamación y de doce meses para la apelación ante el Tribunal Fiscal, contados desde la presentación del recurso.</p>
      <p>En la práctica esos plazos suelen excederse. El vencimiento habilita al contribuyente a dar por denegado el recurso y acudir a la instancia siguiente, que en algunos escenarios es una decisión estratégica conveniente y en otros no. Se evalúa caso por caso.</p>"""),
 ]))

# ---------------------------------------------------------------- 3
PAGES.append(dict(
 slug="/devolucion-de-impuestos/",
 crumb="Devolución de impuestos",
 title="Devolución de impuestos ante SUNAT | Carlos Tolentino Béjar",
 desc="Solicitud de devolución ante SUNAT: saldo no aplicado del ITAN, percepciones y retenciones del IGV, pagos indebidos o en exceso y saldos a favor del exportador.",
 h1="Devolución de impuestos ante SUNAT",
 lead="Recuperar dinero pagado de más es un procedimiento técnico que se gana con sustento contable ordenado. Preparo la solicitud y respondo la verificación posterior de la administración.",
 service_name="Solicitudes de devolución de impuestos",
 service_desc="Preparación y seguimiento de solicitudes de devolución ante SUNAT por pagos indebidos o en exceso, ITAN no aplicado, percepciones y retenciones del IGV y otros saldos a favor.",
 faq_tema="la devolución de impuestos",
 cta_title="¿Tienes saldos a favor que no logras recuperar?",
 cta_text="Revisemos si el importe es recuperable, cuál es el procedimiento que corresponde y qué sustento hace falta reunir antes de presentar la solicitud.",
 destacado="El error más común es presentar la solicitud antes de tener el sustento listo. La verificación posterior llega con requerimientos de plazo corto y una respuesta improvisada convierte una devolución procedente en una denegatoria.",
 relacionados=rels("/devolucion-de-impuestos/"),
 secciones=[
  ("Qué conceptos se pueden solicitar en devolución",
   """      <p>No todo saldo a favor sigue el mismo procedimiento. Los conceptos que trabajo con más
      frecuencia son:</p>
      <ul>
        <li><strong>Pagos indebidos o en exceso.</strong> Tributos pagados sin obligación legal o por
        encima de lo debido, incluidos aportes retenidos sin sustento.</li>
        <li><strong>Saldo no aplicado del ITAN.</strong> El Impuesto Temporal a los Activos Netos se
        aplica contra los pagos a cuenta y la regularización del Impuesto a la Renta; el saldo que no
        llega a aplicarse puede solicitarse en devolución.</li>
        <li><strong>Percepciones y retenciones del IGV.</strong> Importes acumulados que no se agotan
        contra el impuesto por pagar.</li>
        <li><strong>Saldo a favor del exportador.</strong> Con su propio régimen de compensación y
        devolución.</li>
        <li><strong>Retenciones de renta en exceso</strong> en supuestos de personas naturales.</li>
      </ul>"""),
  ("Cómo se prepara una solicitud que resista la verificación",
   """      <p>La solicitud en sí es un trámite breve. Lo que define el resultado es lo que hay detrás:</p>
      <ol>
        <li><strong>Determinación del importe.</strong> Reconstrucción periodo por periodo de lo pagado,
        lo aplicado y lo que efectivamente quedó a favor.</li>
        <li><strong>Conciliación con lo declarado.</strong> Las declaraciones juradas, el registro
        contable y los pagos deben contar la misma historia.</li>
        <li><strong>Verificación de la prescripción.</strong> El derecho a solicitar la devolución
        prescribe, y ese plazo se computa desde momentos distintos según el concepto.</li>
        <li><strong>Armado del expediente de sustento.</strong> Antes de presentar, no después.</li>
        <li><strong>Respuesta a los requerimientos de verificación.</strong> Aquí se resuelve la mayoría
        de los casos.</li>
      </ol>
      <p>El procedimiento y los formularios vigentes se consultan en el portal de
      <a href="https://www.sunat.gob.pe/" target="_blank" rel="noopener">SUNAT</a>.</p>"""),
  ("Plazos y qué ocurre si la administración no responde",
   """      <p>El Código Tributario fija un plazo legal para que la administración resuelva las solicitudes de
      devolución, computado desde su presentación. Vencido ese plazo sin pronunciamiento, el solicitante
      puede considerar denegada la solicitud e interponer el recurso que corresponda, sin quedar a la
      espera indefinida.</p>
      <p>La devolución procedente se paga con los intereses que la ley reconoce, calculados desde la fecha
      del pago indebido o en exceso.</p>"""),
  ("Devolución denegada: qué se puede hacer",
   """      <p>Una resolución que deniega la devolución es impugnable. El camino es el mismo del procedimiento
      contencioso tributario: reclamación y, de ser necesario, apelación ante el Tribunal Fiscal.</p>
      <p>En mi experiencia, la mayoría de denegatorias no se debe a que el importe no exista, sino a que el
      sustento presentado durante la verificación fue insuficiente o llegó fuera de plazo. Eso se puede
      corregir en la etapa impugnatoria, aunque cuesta más trabajo que haberlo hecho bien desde el inicio.</p>"""),
 ],
 faqs=[
  ("¿Cuánto demora una devolución de impuestos en SUNAT?",
   "El Código Tributario fija un plazo legal para resolver, contado desde la presentación de la solicitud. En la práctica el tiempo real depende de la verificación: si la administración requiere sustento adicional, el expediente se extiende hasta que la revisión concluya. Una solicitud bien sustentada desde el inicio se resuelve sensiblemente más rápido.",
   """      <p>El Código Tributario fija un plazo legal para resolver, contado desde la presentación de la solicitud.</p>
      <p>El tiempo real depende de la verificación posterior. Si la administración requiere sustento adicional, el expediente se extiende hasta que la revisión concluya. Una solicitud presentada con el sustento completo desde el inicio se resuelve sensiblemente más rápido que una que se va completando a requerimiento.</p>"""),
  ("¿Puedo pedir la devolución de impuestos de hace varios años?",
   "Depende de la prescripción. El derecho a solicitar la devolución prescribe en el plazo fijado por el Código Tributario, y el cómputo se inicia en momentos distintos según el concepto de que se trate. Antes de preparar el expediente conviene verificar si el derecho sigue vigente y si existió algún acto que haya interrumpido el plazo.",
   """      <p>Depende de la prescripción. El derecho a solicitar la devolución prescribe en el plazo fijado por el Código Tributario y el cómputo se inicia en momentos distintos según el concepto.</p>
      <p>Antes de armar el expediente verifico dos cosas: si el derecho sigue vigente y si existió algún acto que haya interrumpido o suspendido el plazo. Es lo primero que se revisa, porque determina si tiene sentido invertir en el resto.</p>"""),
  ("¿Conviene solicitar la devolución o compensar el saldo?",
   "Son alternativas distintas con consecuencias distintas. La compensación aplica el saldo contra deuda propia y suele ser más rápida; la devolución recupera efectivo pero abre una verificación. La elección depende de la posición de caja de la empresa, de la existencia de deuda pendiente y del riesgo de que la verificación abra otros frentes.",
   """      <p>Son alternativas distintas con consecuencias distintas.</p>
      <ul>
        <li><strong>Compensación:</strong> aplica el saldo contra deuda tributaria propia. Suele ser más rápida y menos expuesta.</li>
        <li><strong>Devolución:</strong> recupera efectivo, pero abre una verificación sobre los periodos involucrados.</li>
      </ul>
      <p>La elección depende de la posición de caja, de la existencia de deuda pendiente y del riesgo de que la verificación abra otros frentes. Es una decisión que se toma con números, no por preferencia.</p>"""),
 ]))

# ---------------------------------------------------------------- 4
PAGES.append(dict(
 slug="/defensa-sunafil/",
 crumb="Defensa ante SUNAFIL",
 title="Defensa ante inspecciones de SUNAFIL | Carlos Tolentino Béjar",
 desc="Asesoría y defensa ante inspecciones de SUNAFIL: respuesta a requerimientos, descargos frente a actas de infracción, procedimiento sancionador y prevención laboral.",
 h1="Defensa ante SUNAFIL para empresas",
 lead="Acompañamiento durante la inspección laboral, descargos frente al acta de infracción y defensa en el procedimiento administrativo sancionador, con la liquidación de beneficios verificada por un contador.",
 service_name="Defensa ante inspecciones y procedimientos de SUNAFIL",
 service_desc="Asistencia al empleador durante la actuación inspectiva de SUNAFIL, descargos, procedimiento administrativo sancionador y prevención en materia laboral.",
 faq_tema="la defensa ante SUNAFIL",
 cta_title="¿Recibiste una visita inspectiva o un requerimiento de SUNAFIL?",
 cta_text="La forma en que se responde el primer requerimiento condiciona todo el procedimiento posterior. Cuéntame qué te notificaron y qué plazo te dieron.",
 destacado="En materia laboral el reparo se prueba con planillas, boletas y registros. Un descargo bien argumentado que no cuadra con la liquidación no sirve, y una liquidación correcta sin argumento jurídico tampoco. La defensa útil necesita las dos cosas.",
 relacionados=rels("/defensa-sunafil/"),
 secciones=[
  ("Cómo funciona la inspección del trabajo",
   """      <p>La fiscalización laboral se desarrolla en dos momentos claramente distintos, y conviene no
      confundirlos:</p>
      <ul>
        <li><strong>Actuación inspectiva.</strong> El inspector visita el centro de trabajo o requiere
        documentación (planillas, boletas, contratos, registros de asistencia, documentación de seguridad
        y salud). Puede emitir medidas de requerimiento para subsanar incumplimientos.</li>
        <li><strong>Procedimiento administrativo sancionador.</strong> Si la actuación termina en acta de
        infracción, se abre un procedimiento donde el empleador presenta descargos y la autoridad resuelve
        imponiendo o no la multa.</li>
      </ul>
      <p>La subsanación oportuna durante la actuación inspectiva es, en muchos casos, la vía más eficiente
      para evitar la sanción. El detalle de etapas y plazos vigentes está publicado por
      <a href="https://www.sunafil.gob.pe/" target="_blank" rel="noopener">SUNAFIL</a> y en el
      <a href="https://www.gob.pe/sunafil" target="_blank" rel="noopener">portal del Estado peruano</a>.</p>"""),
  ("Materias que la inspección revisa con más frecuencia",
   """      <ul>
        <li>Registro de trabajadores en planilla y correcta calificación del vínculo laboral.</li>
        <li>Pago de remuneraciones, gratificaciones, CTS y vacaciones.</li>
        <li>Jornada de trabajo, horas extras y registro de asistencia.</li>
        <li>Contratos sujetos a modalidad y su causa objetiva.</li>
        <li>Seguridad y salud en el trabajo, conforme a la Ley 29783.</li>
        <li>Uso indebido de locación de servicios para relaciones que son laborales.</li>
        <li>Régimen MYPE y su acreditación.</li>
      </ul>"""),
  ("Qué hago cuando llega el requerimiento",
   """      <ol>
        <li><strong>Identifico la materia y el plazo.</strong> Qué se está fiscalizando exactamente y hasta
        cuándo hay que responder.</li>
        <li><strong>Audito la planilla.</strong> Antes de argumentar, verifico si el incumplimiento existe
        y cuánto costaría regularizarlo. Ese cálculo cambia la estrategia.</li>
        <li><strong>Decido entre subsanar o discutir.</strong> Cuando el incumplimiento es real y
        subsanable, subsanar a tiempo suele ser más barato que litigar.</li>
        <li><strong>Preparo el descargo.</strong> Con el sustento documentario ordenado y la liquidación
        verificada.</li>
        <li><strong>Sigo el procedimiento</strong> hasta la resolución, y de ser necesario en la vía
        impugnatoria.</li>
      </ol>"""),
  ("Prevención: lo que cuesta menos",
   """      <p>La mayoría de multas laborales que he visto no nacen de una mala intención sino de una
      documentación desordenada: contratos sin causa objetiva bien redactada, registros de asistencia
      incompletos, documentación de seguridad y salud desactualizada.</p>
      <p>Una revisión preventiva de planillas, contratos y registros cuesta una fracción de lo que cuesta
      una defensa, y es la única intervención que evita el problema en lugar de administrarlo. Trabajo
      esto junto con el servicio de <a href="/servicios-contables-empresas/">outsourcing contable y de
      planillas</a>.</p>"""),
 ],
 faqs=[
  ("¿Qué debo hacer si un inspector de SUNAFIL llega a mi empresa?",
   "Atender la diligencia, identificar al inspector y solicitar copia de la orden de inspección, registrar qué documentación se solicita y en qué plazo, y no entregar información que no haya sido requerida. Lo que se declara y se entrega durante la actuación inspectiva queda registrado y condiciona el resto del procedimiento.",
   """      <p>Atiende la diligencia con orden y sin improvisar:</p>
      <ul>
        <li>Identifica al inspector y pide copia de la orden de inspección.</li>
        <li>Registra qué documentación se solicita y qué plazo se otorga.</li>
        <li>Entrega lo requerido, revisado previamente, y nada más que eso.</li>
        <li>Designa a una sola persona como interlocutora, para evitar respuestas contradictorias.</li>
      </ul>
      <p>Lo que se declara y se entrega durante la actuación inspectiva queda registrado y condiciona todo el procedimiento posterior.</p>"""),
  ("¿Se puede reducir una multa de SUNAFIL?",
   "El régimen de la inspección del trabajo contempla supuestos de reducción de la sanción, principalmente vinculados a la subsanación de la conducta infractora y al reconocimiento de la responsabilidad dentro de los plazos previstos. La procedencia y el porcentaje dependen de la etapa del procedimiento y del tipo de infracción, por lo que la evaluación debe hacerse antes de que venza el plazo de descargo.",
   """      <p>El régimen de la inspección del trabajo contempla supuestos de reducción de la sanción, vinculados principalmente a la subsanación de la conducta infractora y al reconocimiento de responsabilidad dentro de los plazos previstos.</p>
      <p>La procedencia y el porcentaje dependen de la etapa del procedimiento y del tipo de infracción, de modo que la evaluación debe hacerse antes de que venza el plazo de descargo, no después. Conviene verificar el régimen vigente al momento del caso en el portal de <a href="https://www.sunafil.gob.pe/" target="_blank" rel="noopener">SUNAFIL</a>.</p>"""),
  ("¿Conviene subsanar el incumplimiento o discutirlo?",
   "Depende de si el incumplimiento existe y de cuánto cuesta regularizarlo frente a la multa esperada. Cuando el incumplimiento es real y subsanable dentro del plazo otorgado, subsanar suele ser la vía más eficiente. Cuando la imputación es discutible o parte de una calificación jurídica equivocada del vínculo, corresponde defender la posición.",
   """      <p>Depende de dos cosas: si el incumplimiento realmente existe y cuánto cuesta regularizarlo frente a la multa esperada.</p>
      <p>Cuando el incumplimiento es real y subsanable dentro del plazo, subsanar suele ser la vía más eficiente. Cuando la imputación es discutible, o parte de una calificación jurídica equivocada del vínculo laboral, corresponde defender la posición con sustento.</p>
      <p>Esa decisión exige tener la liquidación hecha. Por eso audito la planilla antes de redactar cualquier escrito.</p>"""),
 ]))

# ---------------------------------------------------------------- 5
PAGES.append(dict(
 slug="/derecho-societario/",
 crumb="Derecho societario",
 title="Abogado societario en Lima | Carlos Tolentino Béjar",
 desc="Asesoría societaria en Lima: constitución de empresas, actas de junta y directorio, poderes, aumento de capital, reorganización, disolución y liquidación ante SUNARP.",
 h1="Derecho societario: de la constitución al cierre de la sociedad",
 lead="Actos societarios redactados para inscribirse sin observaciones y para sostener decisiones que tienen efecto tributario y patrimonial, no solo registral.",
 service_name="Asesoría en derecho societario y corporativo",
 service_desc="Constitución de sociedades, acuerdos societarios, poderes, reorganización, disolución y liquidación conforme a la Ley General de Sociedades e inscripción ante SUNARP.",
 faq_tema="derecho societario",
 cta_title="¿Necesitas formalizar un acuerdo societario?",
 cta_text="Dime qué decisión tomó la junta o el directorio y para qué necesitas el documento, y te indico qué se requiere para que quede correctamente inscrito.",
 destacado="Un acta mal redactada se descubre tarde: cuando el registrador la observa, cuando el banco no reconoce el poder o cuando SUNAT cuestiona el efecto tributario del acuerdo. El costo de rehacerla siempre supera el de redactarla bien.",
 relacionados=rels("/derecho-societario/"),
 secciones=[
  ("Actos societarios que trabajo",
   """      <ul>
        <li><strong>Constitución de sociedades.</strong> S.A.C., S.A., S.R.L. y E.I.R.L., con estatuto
        adecuado al negocio real y no a una plantilla genérica.</li>
        <li><strong>Actas de junta general y de directorio.</strong> Convocatoria, quórum, orden del día y
        acuerdos redactados para ser inscribibles.</li>
        <li><strong>Otorgamiento y revocatoria de poderes.</strong> Con facultades delimitadas según el
        riesgo que asume el apoderado.</li>
        <li><strong>Aumento y reducción de capital.</strong> Por aportes dinerarios, no dinerarios o
        capitalización de créditos.</li>
        <li><strong>Modificación de estatutos</strong> y cambios de objeto social, domicilio o
        denominación.</li>
        <li><strong>Reorganización societaria.</strong> Fusión, escisión y reorganización simple.</li>
        <li><strong>Disolución, liquidación y extinción,</strong> con la baja correspondiente.</li>
      </ul>"""),
  ("Por qué la revisión tributaria del acuerdo importa",
   """      <p>Casi todo acuerdo societario relevante tiene una consecuencia tributaria: la distribución de
      utilidades, la capitalización de créditos, el aporte de bienes, la reorganización, la reducción de
      capital, el préstamo de un socio a la sociedad.</p>
      <p>Redactar el acta sin revisar ese efecto es la forma más silenciosa de generar una contingencia.
      Reviso ambos planos en el mismo documento, que es exactamente la ventaja de tener las dos
      formaciones. Cuando el acuerdo involucra operaciones entre partes vinculadas, además corresponde
      considerar las reglas de precios de transferencia.</p>"""),
  ("Disolución y liquidación ordenada",
   """      <p>Cerrar una empresa mal es más caro que cerrarla bien. Un cierre ordenado comprende:</p>
      <ol>
        <li>Acuerdo de disolución adoptado por el órgano competente y con la causal correcta.</li>
        <li>Nombramiento e inscripción del liquidador.</li>
        <li>Realización de activos y pago de pasivos en el orden que corresponde.</li>
        <li>Tratamiento de las contingencias tributarias y laborales pendientes.</li>
        <li>Balance final de liquidación y distribución del remanente entre los socios.</li>
        <li>Extinción registral y baja del RUC.</li>
      </ol>
      <p>La inscripción de cada acto se tramita ante <a href="https://www.sunarp.gob.pe/" target="_blank" rel="noopener">SUNARP</a>
      y la baja del RUC ante <a href="https://www.sunat.gob.pe/" target="_blank" rel="noopener">SUNAT</a>.</p>"""),
  ("Estructura patrimonial y protección de activos",
   """      <p>Para grupos familiares y empresarios con varios negocios trabajo la separación entre el
      patrimonio operativo y el patrimonio de riesgo: qué sociedad tiene los inmuebles, cuál opera, cómo
      se documentan los servicios entre ellas y qué cláusulas estatutarias ordenan la sucesión.</p>
      <p>Todo diseño de este tipo debe sostenerse tributariamente y cumplir la obligación de declarar
      beneficiarios finales. Una estructura que solo funciona en el papel es una contingencia esperando
      una fiscalización.</p>"""),
 ],
 faqs=[
  ("¿Cuánto demora constituir una empresa en el Perú?",
   "El plazo depende de la modalidad elegida y de la notaría, y se compone de tres etapas: elaboración de la minuta, escritura pública e inscripción registral ante SUNARP, seguida de la obtención del RUC. Lo que suele demorar no es el trámite sino la definición previa del estatuto, el objeto social y el régimen de poderes.",
   """      <p>El plazo depende de la modalidad elegida y de la notaría. El trámite tiene tres etapas: minuta, escritura pública e inscripción registral ante SUNARP, seguida de la obtención del RUC.</p>
      <p>Lo que suele demorar no es el trámite en sí sino la definición previa: qué tipo societario conviene, cómo se redacta el objeto social, qué facultades tendrá el gerente y cómo se reparte el capital. Definir eso bien al inicio evita modificaciones estatutarias costosas después.</p>"""),
  ("¿Puedo redactar yo mismo el acta de junta general?",
   "Legalmente el acta puede ser redactada por la propia sociedad. El riesgo está en los requisitos de validez: convocatoria, quórum, mayorías, contenido del acuerdo y formalidades del libro. Un defecto en cualquiera de ellos produce observaciones registrales o, peor, un acuerdo impugnable años después.",
   """      <p>Legalmente sí, la sociedad puede redactar sus propias actas.</p>
      <p>El riesgo está en los requisitos de validez: convocatoria, quórum, mayorías exigidas para cada tipo de acuerdo, contenido y formalidades del libro. Un defecto en cualquiera de ellos genera observaciones registrales o, en el peor escenario, un acuerdo impugnable años después, cuando ya se tomaron decisiones sobre esa base.</p>"""),
  ("¿Qué pasa si dejo la empresa inactiva en lugar de liquidarla?",
   "La sociedad inactiva sigue existiendo y sigue obligada: mantiene obligaciones formales ante SUNAT y su condición registral vigente. La baja de oficio del RUC no extingue la sociedad ni las contingencias pendientes. Por eso, cuando la empresa ya no operará, el cierre formal suele ser más económico que la inactividad prolongada.",
   """      <p>La sociedad inactiva sigue existiendo y sigue obligada: mantiene obligaciones formales ante SUNAT y su partida registral vigente.</p>
      <p>La baja de oficio del RUC no extingue la sociedad ni cancela las contingencias pendientes, que continúan corriendo. Por eso, cuando la empresa ya no va a operar, el cierre formal ordenado suele costar menos que una inactividad prolongada que se descubre cuando alguien necesita vender, heredar o contratar.</p>"""),
 ]))

# ---------------------------------------------------------------- 6
PAGES.append(dict(
 slug="/abogado-aduanero/",
 crumb="Abogado aduanero",
 title="Abogado aduanero en Lima | Carlos Tolentino Béjar",
 desc="Asesoría aduanera en Perú: restitución de derechos arancelarios (drawback), clasificación arancelaria, valoración, infracciones y fiscalización posterior de SUNAT Aduanas.",
 h1="Asesoría y defensa en materia aduanera",
 lead="Operaciones de comercio exterior revisadas antes de que la fiscalización posterior las revise: drawback, clasificación, valoración y defensa frente a sanciones aduaneras.",
 service_name="Asesoría y defensa en materia aduanera",
 service_desc="Asesoría en régimen de restitución de derechos arancelarios, clasificación arancelaria, valoración y defensa ante procedimientos de la autoridad aduanera en el Perú.",
 faq_tema="materia aduanera",
 cta_title="¿Tu operación de comercio exterior fue observada?",
 cta_text="Los procedimientos aduaneros tienen plazos propios y sanciones que se aplican de forma objetiva. Cuéntame qué régimen y qué documento recibiste.",
 destacado="La fiscalización posterior aduanera revisa operaciones ya numeradas y despachadas. Es decir, cuando llega, la operación ya no se puede corregir: solo se puede sustentar. Por eso el trabajo útil es anterior al despacho.",
 relacionados=rels("/abogado-aduanero/"),
 secciones=[
  ("Materias que atiendo",
   """      <ul>
        <li><strong>Restitución de derechos arancelarios (drawback).</strong> Verificación del cumplimiento
        de los requisitos del régimen, armado del expediente y atención de la fiscalización posterior.</li>
        <li><strong>Clasificación arancelaria.</strong> Sustento de la subpartida aplicada y discusión de
        reclasificaciones que modifican la carga tributaria de la importación.</li>
        <li><strong>Valoración aduanera.</strong> Duda razonable sobre el valor declarado y sustento del
        valor de transacción.</li>
        <li><strong>Infracciones y sanciones aduaneras.</strong> Multas, comiso y la evaluación de la
        procedencia del régimen de incentivos.</li>
        <li><strong>Regímenes aduaneros.</strong> Importación para el consumo, admisión temporal,
        reposición de mercancías y sus obligaciones asociadas.</li>
      </ul>
      <p>La normativa y los procedimientos vigentes se publican en el portal de
      <a href="https://www.sunat.gob.pe/legislacion/procedim/" target="_blank" rel="noopener">procedimientos aduaneros de SUNAT</a>.</p>"""),
  ("Drawback: donde se concentran las observaciones",
   """      <p>El régimen de restitución de derechos arancelarios permite a determinados exportadores recuperar
      un porcentaje del valor exportado cuando el bien incorpora insumos importados que pagaron derechos.
      Es un beneficio legítimo y, al mismo tiempo, uno de los focos habituales de fiscalización posterior.</p>
      <p>Las observaciones suelen concentrarse en los mismos puntos:</p>
      <ul>
        <li>Trazabilidad entre el insumo importado y el producto exportado.</li>
        <li>Sustento del proceso productivo y del porcentaje de incorporación declarado.</li>
        <li>Documentación del proveedor y de la operación de compra local del insumo importado.</li>
        <li>Cumplimiento de los plazos y condiciones del régimen.</li>
      </ul>
      <p>Como los porcentajes y condiciones del régimen se han modificado en el tiempo, la revisión se hace
      siempre contra la norma vigente a la fecha de la exportación, no contra la actual.</p>"""),
  ("Fiscalización posterior y defensa",
   """      <p>La autoridad aduanera puede revisar la operación después del despacho. En esa etapa el
      contribuyente ya no puede modificar la declaración: solo puede sustentarla.</p>
      <p>La defensa se construye con el expediente de la operación completo, la trazabilidad documentaria y,
      cuando corresponde, la discusión técnica sobre clasificación o valoración. Si el procedimiento deriva
      en resoluciones impugnables, la vía es la misma del procedimiento contencioso tributario:
      reclamación y apelación ante el Tribunal Fiscal.</p>"""),
 ],
 faqs=[
  ("¿Qué revisa SUNAT en una fiscalización posterior de drawback?",
   "Principalmente la trazabilidad entre el insumo importado y el bien exportado: que el insumo efectivamente se haya incorporado al producto, que el porcentaje declarado corresponda al proceso productivo real y que la documentación de compra e importación sustente esa cadena. También verifica el cumplimiento de los plazos y condiciones del régimen.",
   """      <p>Principalmente la trazabilidad entre el insumo importado y el bien exportado.</p>
      <ul>
        <li>Que el insumo efectivamente se haya incorporado al producto exportado.</li>
        <li>Que el porcentaje declarado corresponda al proceso productivo real.</li>
        <li>Que la documentación de importación y de compra local sustente toda la cadena.</li>
        <li>Que se hayan cumplido los plazos y condiciones del régimen vigentes a la fecha de la operación.</li>
      </ul>
      <p>Un expediente armado desde el inicio de la operación resiste esta revisión. Uno reconstruido a posteriori casi nunca lo hace.</p>"""),
  ("¿Puedo discutir una reclasificación arancelaria de SUNAT?",
   "Sí. La reclasificación se materializa en actos impugnables por la vía del procedimiento contencioso tributario. La discusión es técnica: exige sustentar la subpartida aplicada con las reglas generales de interpretación de la nomenclatura, las notas de sección y de capítulo, y la descripción real de la mercancía.",
   """      <p>Sí. La reclasificación se materializa en actos impugnables por la vía del procedimiento contencioso tributario: reclamación y apelación ante el Tribunal Fiscal.</p>
      <p>La discusión es técnica antes que jurídica. Exige sustentar la subpartida aplicada con las reglas generales de interpretación de la nomenclatura, las notas de sección y de capítulo, y sobre todo con la descripción real de la mercancía, incluidas fichas técnicas y composición.</p>"""),
  ("¿Las sanciones aduaneras admiten reducción?",
   "El régimen aduanero contempla un sistema de incentivos que reduce el monto de la multa según el momento en que se subsana la infracción y se efectúa el pago. La procedencia y el porcentaje dependen de la etapa, por lo que el cálculo debe hacerse apenas se detecta la infracción y no cuando la cobranza ya está en curso.",
   """      <p>El régimen aduanero contempla un sistema de incentivos que reduce el monto de la multa según el momento en que se subsana la infracción y se realiza el pago.</p>
      <p>La procedencia y el porcentaje dependen de la etapa en que se actúe, de modo que el cálculo debe hacerse apenas se detecta la infracción. Cuando la cobranza ya está en curso, el margen de reducción es sensiblemente menor.</p>"""),
 ]))

# ---------------------------------------------------------------- 7
PAGES.append(dict(
 slug="/servicios-contables-empresas/",
 crumb="Servicios contables para empresas",
 title="Servicios contables para empresas | Carlos Tolentino Béjar",
 desc="Outsourcing contable y de planillas, estados financieros, auditoría financiera y peritaje contable en Lima, a cargo de un contador público colegiado y abogado.",
 h1="Servicios contables y financieros para empresas",
 lead="Contabilidad llevada con criterio tributario desde el primer asiento, para que el cierre del ejercicio no se convierta en la contingencia del año siguiente.",
 service_name="Servicios contables y financieros para empresas",
 service_desc="Outsourcing contable y de planillas, preparación de estados financieros, auditoría financiera y tributaria, peritaje contable judicial y estructuración financiera.",
 faq_tema="los servicios contables",
 cta_title="¿Tu contabilidad está al día pero no te da información para decidir?",
 cta_text="Conversemos sobre el estado actual de tus libros y qué necesitas que la contabilidad te muestre. La primera revisión no tiene costo.",
 destacado="La diferencia entre una contabilidad que solo cumple y una que sirve está en el criterio con que se registra. Un gasto correctamente sustentado desde el asiento inicial es una discusión que no se tendrá con SUNAT tres años después.",
 relacionados=rels("/servicios-contables-empresas/"),
 secciones=[
  ("Qué incluye el servicio",
   """      <ul>
        <li><strong>Outsourcing contable.</strong> Registro de operaciones, libros electrónicos,
        declaraciones mensuales y anuales, y cierre del ejercicio.</li>
        <li><strong>Outsourcing de planillas.</strong> Cálculo de remuneraciones, aportes, beneficios
        sociales, CTS, gratificaciones y liquidaciones, con la documentación laboral ordenada.</li>
        <li><strong>Estados financieros.</strong> Preparación conforme al marco contable aplicable, con
        notas y anexos que sustentan cada cifra.</li>
        <li><strong>Auditoría financiera y tributaria.</strong> Revisión independiente y detección de
        contingencias antes de que las detecte la administración.</li>
        <li><strong>Peritaje contable judicial.</strong> Informes periciales y revisión de pericias de la
        contraparte en procesos civiles, laborales y penales.</li>
        <li><strong>Estructuración y modelamiento financiero.</strong> Proyecciones, evaluación de
        proyectos y análisis de viabilidad.</li>
      </ul>"""),
  ("Contabilidad con criterio tributario",
   """      <p>La mayoría de reparos que discuto en fiscalización pudo evitarse en el momento del registro: un
      comprobante que no cumple requisitos, un gasto sin sustento de causalidad, una operación no
      bancarizada, una provisión sin respaldo.</p>
      <p>Llevar la contabilidad sabiendo cómo se fiscaliza cambia las decisiones cotidianas del área. Es la
      misma razón por la que un cliente que ya enfrentó una fiscalización rara vez vuelve a un servicio
      contable puramente operativo.</p>"""),
  ("Estados financieros que sirven para decidir",
   """      <p>Los estados financieros tienen dos destinatarios y ambos importan: la administración tributaria
      y el propio empresario.</p>
      <p>Para el primero deben ser consistentes con lo declarado y estar respaldados. Para el segundo deben
      responder preguntas concretas: dónde se está perdiendo margen, cuánto capital de trabajo exige el
      crecimiento, si el negocio genera caja o solo utilidad contable. Preparo la información para que
      responda ambas cosas, incluidas las presentaciones que exige la junta general de accionistas.</p>"""),
  ("Peritaje contable judicial",
   """      <p>Como Perito Contable Judicial elaboro informes periciales sobre cuantificación de daños, revisión
      de cuentas, determinación de deudas y análisis de operaciones cuestionadas en sede judicial.</p>
      <p>También reviso pericias presentadas por la contraparte: es frecuente que un informe pericial
      contenga supuestos metodológicos discutibles que nadie ha cuestionado técnicamente porque el abogado
      del caso no es contador.</p>"""),
 ],
 faqs=[
  ("¿Cuánto cuesta el outsourcing contable para una pequeña empresa?",
   "El honorario mensual depende del volumen de operaciones, del número de trabajadores en planilla y del régimen tributario de la empresa. Se cotiza después de revisar esos tres datos y se entrega por escrito antes de iniciar, sin cobros adicionales por las declaraciones incluidas en el alcance.",
   """      <p>El honorario mensual depende de tres variables: volumen de comprobantes y operaciones, número de trabajadores en planilla y régimen tributario de la empresa.</p>
      <p>Se cotiza después de revisar esos datos y se entrega por escrito antes de iniciar, con el alcance definido. Las declaraciones comprendidas en el alcance no generan cobros adicionales.</p>"""),
  ("¿Pueden ordenar una contabilidad atrasada de años anteriores?",
   "Sí, y es un trabajo que conviene hacer antes de que la administración lo requiera. El proceso comprende la reconstrucción del registro con la documentación disponible, la evaluación de las declaraciones presentadas, la determinación de las omisiones y la evaluación del régimen de gradualidad aplicable a las infracciones detectadas.",
   """      <p>Sí, y conviene hacerlo antes de que la administración lo requiera, no después.</p>
      <p>El proceso comprende cuatro pasos: reconstrucción del registro con la documentación disponible, evaluación de las declaraciones ya presentadas, determinación de las omisiones y evaluación del régimen de gradualidad aplicable a las infracciones detectadas.</p>
      <p>La regularización voluntaria casi siempre cuesta menos que la detectada en fiscalización. Esa diferencia es la que justifica el trabajo.</p>"""),
  ("¿Puede el mismo profesional llevar la contabilidad y la defensa legal?",
   "Sí, y en materia tributaria es una ventaja concreta: quien lleva el registro conoce el sustento de cada operación observada y no necesita reconstruirlo cuando llega el requerimiento. En situaciones donde se requiera una revisión independiente, como una auditoría externa, corresponde separar los roles.",
   """      <p>Sí, y en materia tributaria es una ventaja concreta. Quien lleva el registro conoce el sustento de cada operación observada y no necesita reconstruirlo cuando llega el requerimiento, que es donde se pierde tiempo y calidad de defensa.</p>
      <p>Hay una excepción que conviene decir con claridad: cuando se requiere una revisión independiente, como una auditoría externa destinada a terceros, corresponde separar los roles. La independencia del auditor no es negociable.</p>"""),
 ]))

# =====================================================================
#  SOBRE MÍ
# =====================================================================
COMISION = ("2026-2027","Integrante de la Comisión Consultiva de Derecho Tributario, Aduanero y Comercio Exterior del Colegio de Abogados de Lima.")

PERFIL = [
 ("Trayectoria", [EJERCICIO, COMISION, CARGOS]),
 ("Formación", [CONTADOR, MAESTRIA, (ABOGADO[0],"Abogado por la Universidad Tecnológica del Perú."), MBA]),
 ("Colegiaturas", [("CAL 99302","Colegio de Abogados de Lima."),
                   ("CCPL 47524","Colegio de Contadores Públicos de Lima.")]),
 ("Acreditaciones", [("Peritaje","Perito Contable Judicial."),
                     ("Auditoría","Auditor Financiero."),
                     ("Conciliación","Conciliador Extrajudicial.")]),
]

def build_sobre_mi():
    path = SOBRE_MI[0]
    title = "Trayectoria profesional | Carlos Tolentino Béjar"
    desc = ("Historia, formación, colegiaturas y acreditaciones de Carlos Tolentino Béjar, abogado (CAL 99302) "
            "y contador público colegiado (CCPL 47524) en Lima.")
    ld = jsonld(person(), organization(), website(),
                webpage(path, title, desc, SITE + path + "#breadcrumb", tipo="ProfilePage"),
                breadcrumb(path, SOBRE_MI[1]))
    datos = "\n".join(f'''        <div>
          <h2>{t}</h2>
          <ul class="hitos anchos">
{lista_hitos(hitos)}
          </ul>
        </div>''' for t, hitos in PERFIL)
    rel = "\n".join(f'        <li><a href="{s}">{t} {ICON["arrow"]}</a></li>' for s, t in SERVICIOS)
    body = f'''{header()}
<main id="contenido">
  <section class="page-hero">
    <div class="wrap">
      <nav class="crumbs" aria-label="Ruta de navegación">
        <a href="/">Inicio</a><span aria-hidden="true">/</span>{SOBRE_MI[1]}
      </nav>
      <h1>Carlos Tolentino Béjar, abogado y contador público</h1>
      <p class="lead">Trabajo en materia tributaria, laboral, societaria y contable, con ambas profesiones
        sobre el mismo expediente. Esta es mi historia y estas son mis credenciales.</p>
    </div>
  </section>

  <section class="perfil">
    <div class="wrap tray-grid">
      <div>
        <hr class="rule">
        <h2 class="h2">De trabajar en un mercado de niño a asesorar gerentes y directores de empresas</h2>
        <p class="quote">Sé lo que significa empezar de cero, porque así empecé yo.</p>
        <div class="portrait">
          <img src="/assets/images/carlos-tolentino-560.jpg"
               srcset="/assets/images/carlos-tolentino-400.jpg 400w, /assets/images/carlos-tolentino-560.jpg 560w, /assets/images/carlos-tolentino-800.jpg 800w"
               sizes="300px" width="1122" height="1402" decoding="async"
               alt="Carlos Tolentino Béjar, abogado y contador público colegiado, en su oficina en Lima">
        </div>
      </div>
      <div class="tray-texto">
{HISTORIA}      </div>
    </div>
  </section>

  <section class="areas">
    <div class="wrap">
      <div class="perfil-datos">
{datos}
      </div>
    </div>
  </section>

  <section class="cta-band">
    <div class="wrap">
      <h2>¿Quieres que revise tu caso?</h2>
      <p>El primer contacto de 10 a 15 minutos no tiene costo. Sirve para entender el problema y decidir si
        tengo algo real que aportar.</p>
      <div class="acciones">
        <a class="btn btn-primary" href="/#contacto">Enviar mi consulta</a>
        <a class="btn btn-ghost" href="https://wa.me/{WA}?text={WA_MSG}" target="_blank" rel="noopener">Escribir por WhatsApp</a>
      </div>
    </div>
  </section>

  <section>
    <div class="wrap">
      <hr class="rule">
      <h2 class="h2">Materias que atiendo</h2>
      <ul class="rel">
{rel}
      </ul>
    </div>
  </section>
</main>
'''
    write(path + "index.html", head(title, desc, path, extra=ld) + body + footer())

# =====================================================================
#  POLÍTICA DE PRIVACIDAD
# =====================================================================
def build_privacy():
    path = "/politica-de-privacidad/"
    title = "Política de privacidad | Carlos Tolentino Béjar"
    desc = ("Política de privacidad y tratamiento de datos personales del sitio carlostolentino.pe, "
            "conforme a la Ley 29733 de Protección de Datos Personales del Perú.")
    ld = jsonld(person(), organization(), website(),
                webpage(path, title, desc, SITE + path + "#breadcrumb"),
                breadcrumb(path, "Política de privacidad"))
    body = f'''{header()}
<main id="contenido">
  <section class="page-hero">
    <div class="wrap">
      <nav class="crumbs" aria-label="Ruta de navegación">
        <a href="/">Inicio</a><span aria-hidden="true">/</span>Política de privacidad
      </nav>
      <h1>Política de privacidad</h1>
      <p class="lead">Cómo se tratan los datos personales que envías a través de este sitio, conforme a la
        Ley 29733, Ley de Protección de Datos Personales, y su reglamento.</p>
    </div>
  </section>

  <section>
    <div class="wrap">
      <div class="prosa">
      <p>Vigente desde el {PRIVACIDAD_TXT}.</p>

      <h2>1. Responsable del tratamiento</h2>
      <p>Carlos Tolentino Béjar, abogado (CAL 99302) y contador público colegiado (CCPL 47524), con
      domicilio en Av. La Paz 1150, San Miguel, Lima, Perú. Correo de contacto:
      <a href="mailto:{MAIL}">{MAIL}</a>.</p>

      <h2>2. Datos que se recogen</h2>
      <p>Este sitio recoge únicamente los datos que la persona decide enviar a través del formulario de
      consulta: nombre y apellidos, un medio de contacto (teléfono o correo electrónico), el canal de
      respuesta preferido, la materia de la consulta y la descripción del caso.</p>
      <p>El sitio no utiliza cookies de publicidad ni de seguimiento de terceros. La única información que
      se guarda en el navegador es la preferencia de modo claro u oscuro, almacenada localmente en el
      dispositivo y sin salir de él.</p>

      <h2>3. Finalidad</h2>
      <p>Los datos se utilizan exclusivamente para responder la consulta formulada, evaluar si es posible
      asumir el encargo y, de corresponder, remitir una propuesta de servicios profesionales. No se
      utilizan para envíos publicitarios masivos.</p>

      <h2>4. Base legal y consentimiento</h2>
      <p>El tratamiento se sustenta en el consentimiento libre, previo, expreso e informado que la persona
      otorga al marcar la casilla correspondiente antes de enviar el formulario. Ese consentimiento puede
      revocarse en cualquier momento.</p>

      <h2>5. Conservación</h2>
      <p>Los datos se conservan durante el tiempo necesario para atender la consulta y, si se inicia una
      relación profesional, durante el plazo que exijan las obligaciones legales aplicables al encargo.
      Concluido ese plazo se eliminan o se anonimizan.</p>

      <h2>6. Encargados y transferencias</h2>
      <p>El envío del formulario se procesa mediante un servicio externo de reenvío de formularios
      (Web3Forms), que actúa como encargado del tratamiento y remite el mensaje al correo del responsable.
      El sitio se aloja en una plataforma de hosting de terceros. Ambos proveedores pueden ubicarse fuera
      del territorio peruano, lo que puede implicar un flujo transfronterizo de datos. No se venden ni se
      ceden datos a terceros con fines comerciales.</p>

      <h2>7. Derechos ARCO</h2>
      <p>Toda persona puede ejercer sus derechos de acceso, rectificación, cancelación y oposición
      escribiendo a <a href="mailto:{MAIL}">{MAIL}</a>, indicando su nombre completo, el derecho que ejerce
      y un medio de contacto. La solicitud se atiende dentro de los plazos previstos en la normativa de
      protección de datos personales.</p>
      <p>Si considera que sus derechos no han sido atendidos, puede acudir a la Autoridad Nacional de
      Protección de Datos Personales del Ministerio de Justicia y Derechos Humanos.</p>

      <h2>8. Seguridad</h2>
      <p>El sitio se sirve mediante conexión cifrada (HTTPS). Se aplican medidas razonables para proteger
      la información recibida, sin perjuicio de que ningún medio de transmisión por internet es
      absolutamente infalible.</p>

      <h2>9. Confidencialidad profesional</h2>
      <p>La información enviada a través del formulario se trata como confidencial. El envío de una
      consulta no crea por sí solo una relación profesional entre el remitente y el responsable; esa
      relación se constituye únicamente con la aceptación escrita de una propuesta de servicios. Se
      recomienda no remitir información sensible o documentación reservada antes de que esa relación
      quede formalizada.</p>

      <h2>10. Cambios</h2>
      <p>Esta política puede actualizarse. La fecha de vigencia indicada al inicio señala la versión
      aplicable.</p>
      </div>
    </div>
  </section>
</main>
'''
    write(path + "index.html", head(title, desc, path, extra=ld) + body + footer(revisado=False))



# =====================================================================
#  HERRAMIENTAS GRATIS
#  La lista NO se edita aquí: vive en /herramientas-gratis/herramientas.json
#  y la página la lee al cargar. Para agregar un recurso basta editar ese JSON.
# =====================================================================
HERRAMIENTAS_MAIN = r'''<main id="contenido">
  <section class="page-hero">
    <div class="wrap">
      <nav class="crumbs" aria-label="Ruta de navegación">
        <a href="/">Inicio</a><span aria-hidden="true">/</span>Herramientas gratis
      </nav>
      <h1>Herramientas gratis para empresarios y trabajadores</h1>
      <p class="lead">Calculadoras laborales y financieras, y modelos de documentos listos para descargar. Sin registro y sin costo. Si el resultado te genera dudas, revisamos tu caso en un primer contacto de 15 minutos.</p>
      <a class="btn btn-primary" href="https://wa.me/51994182590?text=Hola%20Dr.%20Tolentino%2C%20vengo%20de%20sus%20herramientas%20gratis%20y%20quisiera%20una%20consulta." target="_blank" rel="noopener">Consultar por WhatsApp <svg viewBox="0 0 256 256" fill="currentColor" aria-hidden="true" focusable="false"><path d="M221.66,133.66l-72,72a8,8,0,0,1-11.32-11.32L196.69,136H40a8,8,0,0,1,0-16H196.69L138.34,61.66a8,8,0,0,1,11.32-11.32l72,72A8,8,0,0,1,221.66,133.66Z"/></svg></a>
    </div>
  </section>
  <section>
    <div class="wrap">
      <div class="tools" id="herramientas" aria-live="polite">
        <p class="tools-msg">Cargando herramientas…</p>
      </div>
      <noscript><p class="tools-msg">Para ver las herramientas necesitas activar JavaScript. También puedes pedirlas por <a href="https://wa.me/51994182590">WhatsApp</a>.</p></noscript>
      <p class="tools-upd">Última actualización: <span id="herr-upd">1 de diciembre de 2026</span>. Los resultados son referenciales y no reemplazan una asesoría para tu caso concreto.</p>
    </div>
  </section>
  <section class="cta-band">
    <div class="wrap">
      <h2>¿Necesitas algo más que una calculadora?</h2>
      <p>Si el cálculo muestra una contingencia con SUNAT o SUNAFIL, o un beneficio mal pagado, cuéntame tu caso y te digo qué opciones tienes.</p>
      <div class="acciones">
        <a class="btn btn-primary" href="/#contacto">Enviar mi consulta</a>
        <a class="btn btn-ghost" href="https://wa.me/51994182590?text=Hola%20Dr.%20Tolentino%2C%20quisiera%20una%20consulta." target="_blank" rel="noopener">Escribir por WhatsApp</a>
      </div>
    </div>
  </section>
</main>
<script>
/* La lista se lee de /herramientas-gratis/herramientas.json: para agregar un recurso basta editar ese archivo. */
(function () {
  var caja = document.getElementById("herramientas");
  var MESES = ["enero","febrero","marzo","abril","mayo","junio","julio","agosto","septiembre","octubre","noviembre","diciembre"];
  var FLECHA = '<svg viewBox="0 0 256 256" fill="currentColor" class="tool-arrow" aria-hidden="true" focusable="false"><path d="M221.66,133.66l-72,72a8,8,0,0,1-11.32-11.32L196.69,136H40a8,8,0,0,1,0-16H196.69L138.34,61.66a8,8,0,0,1,11.32-11.32l72,72A8,8,0,0,1,221.66,133.66Z"/></svg>';
  function el(tag, cls, txt) { var e = document.createElement(tag); if (cls) e.className = cls; if (txt != null) e.textContent = txt; return e; }
  function seguro(u) { return /^https?:\/\//i.test(u) || u.charAt(0) === "/"; }
  function externo(a, u) { a.href = u; if (/^https?:/i.test(u) && u.indexOf(location.origin) !== 0) { a.target = "_blank"; a.rel = "noopener"; } }
  function tarjeta(it) {
    var li = el("li");
    var cuerpo = el("span");
    var nombre = el("span", "tool-name", it.nombre);
    if (it.nuevo) nombre.appendChild(el("span", "tool-new", "Nuevo"));
    cuerpo.appendChild(nombre);
    if (it.descripcion) cuerpo.appendChild(el("span", "tool-desc", it.descripcion));
    var ico = el("span", "tool-ico", it.sigla || "•"); ico.setAttribute("aria-hidden", "true");
    if (it.archivos && it.archivos.length) {
      var caja2 = el("div", "tool doc");
      var files = el("span", "tool-files");
      it.archivos.forEach(function (f) {
        if (!seguro(f.url)) return;
        var a = el("a", null, "Descargar " + f.etiqueta); externo(a, f.url);
        a.setAttribute("aria-label", "Descargar " + it.nombre + " en " + f.etiqueta);
        files.appendChild(a);
      });
      cuerpo.appendChild(files);
      caja2.appendChild(ico); caja2.appendChild(cuerpo); li.appendChild(caja2);
    } else if (it.url && seguro(it.url)) {
      var a = el("a", "tool"); externo(a, it.url);
      a.appendChild(ico); a.appendChild(cuerpo);
      a.insertAdjacentHTML("beforeend", FLECHA);
      li.appendChild(a);
    } else return null;
    return li;
  }
  fetch("/herramientas-gratis/herramientas.json", { cache: "no-cache" })
    .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
    .then(function (d) {
      caja.textContent = "";
      (d.grupos || []).forEach(function (g) {
        var items = (g.items || []).map(tarjeta).filter(Boolean);
        if (!items.length) return;
        var s = el("div", "tool-group");
        s.appendChild(el("h2", null, g.titulo));
        if (g.descripcion) s.appendChild(el("p", null, g.descripcion));
        var ul = el("ul", "tool-list");
        items.forEach(function (li) { ul.appendChild(li); });
        s.appendChild(ul); caja.appendChild(s);
      });
      var f = /^(\d{4})-(\d{2})-(\d{2})$/.exec(d.actualizado || "");
      if (f) document.getElementById("herr-upd").textContent = (+f[3]) + " de " + MESES[+f[2] - 1] + " de " + f[1];
    })
    .catch(function () {
      caja.innerHTML = '<p class="tools-msg">No se pudo cargar la lista. Escríbeme por <a href="https://wa.me/51994182590">WhatsApp</a> y te envío la herramienta que necesitas.</p>';
    });
})();
</script>'''

def build_herramientas():
    path = "/herramientas-gratis/"
    title = "Calculadoras laborales gratis en Perú | Carlos Tolentino Béjar"
    desc = ("Calculadoras gratis de CTS, gratificación, costo laboral y factoring, y modelos de documentos "
            "tributarios para descargar. Sin registro, para empresarios y trabajadores en Perú.")
    ld = jsonld(person(), organization(), website(),
                webpage(path, title, desc, SITE + path + "#breadcrumb"),
                breadcrumb(path, "Herramientas gratis"))
    extra = ('<link rel="stylesheet" href="/assets/css/herramientas.css">\n'
             '<link rel="preload" href="/herramientas-gratis/herramientas.json" as="fetch" crossorigin>\n' + ld)
    body = header() + "\n" + HERRAMIENTAS_MAIN + "\n"
    write(path + "index.html", head(title, desc, path, extra=extra) + body + footer(revisado=False))

# =====================================================================
#  ARCHIVOS DE SOPORTE
# =====================================================================
def build_support():
    urls = [("/", "1.0", "monthly")] + \
           [(s, "0.8", "monthly") for s, _ in SERVICIOS] + \
           [(SOBRE_MI[0], "0.7", "monthly"), (HERRAMIENTAS[0], "0.7", "weekly"), ("/politica-de-privacidad/", "0.3", "yearly")]
    body = "\n".join(
        f"  <url>\n    <loc>{SITE}{u}</loc>\n    <lastmod>{REV}</lastmod>\n"
        f"    <changefreq>{c}</changefreq>\n    <priority>{p}</priority>\n  </url>"
        for u, p, c in urls)
    write("/sitemap.xml",
          '<?xml version="1.0" encoding="UTF-8"?>\n'
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + body + "\n</urlset>\n")

    # Verificación de Google Search Console: el contenido debe ser exactamente este.
    write("/google771572c19f7f36a4.html", "google-site-verification: google771572c19f7f36a4.html")

    write("/robots.txt", f"""# carlostolentino.pe
User-agent: *
Allow: /

# Rastreadores de buscadores con IA: acceso permitido de forma explícita
User-agent: Googlebot
Allow: /

User-agent: Bingbot
Allow: /

User-agent: OAI-SearchBot
Allow: /

User-agent: ChatGPT-User
Allow: /

User-agent: PerplexityBot
Allow: /

User-agent: Google-Extended
Allow: /

Sitemap: {SITE}/sitemap.xml
""")

    write("/manifest.webmanifest", json.dumps({
        "name": "Carlos Tolentino Béjar, abogado y contador",
        "short_name": "C. Tolentino",
        "description": "Abogado tributario y contador público colegiado en Lima, Perú.",
        "start_url": "/",
        "scope": "/",
        "display": "standalone",
        "lang": "es-PE",
        "background_color": "#ffffff",
        "theme_color": "#2e3a59",
        "icons": [
            {"src": "/assets/images/icon-192.png", "sizes": "192x192", "type": "image/png"},
            {"src": "/assets/images/icon-512.png", "sizes": "512x512", "type": "image/png"},
            {"src": "/assets/images/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}
        ]
    }, ensure_ascii=False, indent=2) + "\n")

    servicios_txt = "\n".join(f"- [{t}]({SITE}{s}): página con detalle del servicio y preguntas frecuentes."
                              for s, t in SERVICIOS)
    write("/llms.txt", f"""# Carlos Tolentino Béjar

> Abogado (CAL 99302) y Contador Público Colegiado (CCPL 47524) en Lima, Perú.
> Defensa tributaria ante SUNAT y municipalidades, materia laboral ante SUNAFIL, societaria,
> civil, aduanera, penal económica, contable y financiera. Gerente General de
> Estudio Tolentino S.A.C.

Contacto: {MAIL} | (+51) {TEL_TXT} | Av. La Paz 1150, San Miguel, Lima, Perú.
WhatsApp: https://wa.me/{WA}
Primer contacto de 10 a 15 minutos sin costo. Respuesta dentro de las 24 horas hábiles.
Última revisión del contenido: {REV_TXT}.

## Páginas

- [Inicio]({SITE}/): perfil profesional, áreas de práctica, casos representativos, método de trabajo y preguntas frecuentes.
{servicios_txt}
- [Trayectoria]({SITE}/sobre-mi/): historia personal, formación, colegiaturas y acreditaciones de Carlos Tolentino Béjar.
- [Herramientas gratis]({SITE}/herramientas-gratis/): calculadoras de CTS, gratificación, costo laboral y factoring, y modelos de documentos tributarios descargables.
- [Política de privacidad]({SITE}/politica-de-privacidad/): tratamiento de datos personales conforme a la Ley 29733.

## Notas de uso

- El contenido es informativo y de carácter general. No constituye asesoría legal, tributaria ni contable
  para un caso concreto.
- Los plazos citados corresponden al Código Tributario peruano y deben verificarse contra el acto
  notificado en cada caso.
- No se publican resultados de casos que no puedan sustentarse documentalmente.
""")


def main():
    build_home()
    for p in PAGES:
        build_service(p)
    build_sobre_mi()
    build_privacy()
    build_herramientas()
    build_support()
    print("\nTotal de páginas HTML:", 1 + len(PAGES) + 3)

if __name__ == "__main__":
    main()
