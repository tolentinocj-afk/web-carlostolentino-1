# Informe de rediseño y auditoría
**carlostolentino.pe** | 27 de agosto de 2026

---

## 1. Punto de partida

El sitio anterior era un `index.html` único de 44 KB con las fuentes y el retrato incrustados en
Base64, sin páginas internas, sin datos estructurados válidos para un perfil profesional, sin menú
móvil y con el dominio sin definir. Se conserva íntegro en `_original/index-original.html`.

Nada de la información profesional se eliminó. Lo único que se reescribió fue la forma de
presentarla y el orden de lectura.

---

## 2. Cambios realizados

### Arquitectura
- El sitio pasó de una página a **nueve**: portada, siete páginas de servicio y política de privacidad.
- Cada página de servicio tiene contenido original, sin párrafos duplicados entre ellas, con su propio
  title, meta description, canonical, H1, preguntas frecuentes, llamada a la acción y enlaces internos.
- CSS y JavaScript extraídos a `assets/css/styles.css` y `assets/js/main.js`, compartidos por las nueve
  páginas y cacheables por un año.
- Se añadió `_original/build.py`, que regenera las nueve páginas desde una sola fuente de datos. Evita
  que un cambio de teléfono obligue a editar nueve archivos a mano.

### Interfaz y experiencia
- Estructura reordenada según lo pedido: cabecera, hero, credenciales, áreas de práctica, casos,
  método, trayectoria, preguntas frecuentes, contacto y pie legal.
- **Hero reescrito.** H1 "Abogado tributario y contador para empresas en Lima", texto de apoyo con las
  cuatro entidades, dos llamadas a la acción diferenciadas y línea de confianza con el primer contacto
  gratuito y el tiempo de respuesta.
- **En móvil el mensaje va primero.** El retrato se movió debajo de los CTA y de la línea de confianza,
  de modo que la propuesta comercial ocupa la primera pantalla.
- **Menú hamburguesa accesible**, con `aria-expanded`, `aria-controls`, cierre con Escape, con clic
  exterior y al seleccionar un enlace, bloqueo de scroll y devolución del foco al botón.
- **Barra inferior móvil** con WhatsApp y acceso al formulario, en reemplazo del botón flotante que
  tapaba contenido. Usa `safe-area-inset-bottom` y reserva espacio para no cubrir el formulario.
- **Modo claro y oscuro** con botón en la cabecera, preferencia guardada en el navegador y script
  previo al pintado para evitar el parpadeo.
- Estados completos en botones, campos y formulario: reposo, hover, foco, activo, cargando, éxito y error.
- Sección de preguntas frecuentes nueva, con siete preguntas en la portada y tres o cuatro por página
  de servicio.
- Trayectoria resumida en una línea de tiempo con cinco hitos verificables.

### Conversión
- Llamada a la acción principal presente en la cabecera, en el hero, en la barra móvil y al cierre de
  cada página de servicio, siempre con el mismo texto: "Solicitar evaluación de mi caso".
- Tiempo de respuesta declarado de forma visible: 24 horas hábiles.
- Colegiaturas y acreditaciones en franja propia bajo el hero, incluida la de Auditor Financiero.
- **Formulario con menos fricción:** pasó de cinco campos obligatorios a cuatro (nombre, un solo medio
  de contacto, materia y descripción), más la elección del canal de respuesta entre WhatsApp y correo.
  Si el medio de contacto es un correo, se usa automáticamente como remitente para poder responder.

### SEO técnico
- `<html lang="es-PE">`, un único H1 por página y jerarquía H2/H3 correcta.
- Title y meta description propios y distintos en cada página.
- Canonical, `robots`, Open Graph y Twitter Cards completos con el dominio real.
- Imagen social real de 1200 × 630 px generada a partir del retrato.
- Favicon SVG, apple touch icon, iconos de 192 y 512 px y `manifest.webmanifest`.
- `robots.txt` con permiso explícito a Googlebot, Bingbot, OAI-SearchBot, ChatGPT-User, PerplexityBot
  y Google-Extended, y `sitemap.xml` con las nueve URL.
- Eliminadas todas las referencias a `REEMPLAZAR-DOMINIO.com` y a "Vista previa".

### Datos estructurados
- JSON-LD con `@graph` en las nueve páginas, sustituyendo al `Person` suelto anterior.
- Nodos: `Person`, `Organization`, `WebSite`, `ProfessionalService` (portada), `WebPage`, `Service` y
  `BreadcrumbList` (páginas internas) y `FAQPage`.
- Relaciones declaradas: `worksFor`, `founder`, `employee`, `provider`, `parentOrganization`,
  `isPartOf`, `about`, `breadcrumb`, `hasCredential`, `alumniOf`, `knowsAbout`, `areaServed` y `sameAs`.
- No se declaró ningún `aggregateRating`, `review`, `award` ni `priceRange` numérico, porque no existe
  respaldo para ninguno.

### GEO, buscadores con IA
- Preguntas redactadas como consultas reales, con la respuesta directa en el primer párrafo.
- Autor, colegiaturas y fecha de revisión visibles en el pie de cada página.
- Enlaces a fuentes oficiales: SUNAT, Tribunal Fiscal del MEF, SUNAFIL, gob.pe y SUNARP.
- Todo el contenido relevante está en el HTML servido, sin depender de JavaScript.
- `llms.txt` como complemento, sin sustituir sitemap, robots ni datos estructurados.

### Rendimiento
- Eliminadas las imágenes y fuentes en Base64 y las etiquetas `<link data-x>` heredadas.
- Retrato en AVIF, WebP y JPG, en cuatro tamaños, con `srcset`, `sizes`, `width`, `height` y
  `fetchpriority="high"` solo en la imagen del hero.
- Fuentes variables autoalojadas con `font-display: swap` y `preload`.
- JavaScript con `defer`, sin dependencias externas, 6 KB sin comprimir.
- Caché de un año para `/assets/` y compresión a cargo de Vercel.

### Accesibilidad
- Enlace "Saltar al contenido" como primer elemento tabulable.
- Foco visible en todos los controles, navegación completa por teclado.
- Etiquetas asociadas a cada campo, `aria-invalid` y `aria-describedby` en los errores, mensajes
  anunciados por `aria-live` y foco llevado al primer campo incorrecto.
- Botones de icono con etiqueta accesible, `aria-pressed` en el conmutador de tema.
- Objetivos táctiles de 44 px o más.
- `prefers-reduced-motion` respetado en todas las animaciones.

### Seguridad y privacidad
- Cabeceras en `vercel.json`: HSTS, CSP, `X-Content-Type-Options`, `Referrer-Policy`,
  `X-Frame-Options` y `Permissions-Policy`.
- Campo trampa invisible, bloqueo de envíos duplicados y respaldo por WhatsApp y correo.
- Política de privacidad completa conforme a la Ley 29733, enlazada desde el consentimiento del
  formulario, con derechos ARCO, encargados del tratamiento y flujo transfronterizo declarados.
- Ningún secreto en el frontend: la Access Key de Web3Forms es pública por diseño y solo sirve para
  enviar correo al titular.

---

## 3. Resultados de las validaciones

Todas las pruebas se ejecutaron sobre el sitio servido localmente, con Chromium.

### Lighthouse, perfil móvil

| Página | Rendimiento | Accesibilidad | Buenas prácticas | SEO | LCP | CLS | TBT |
|---|---|---|---|---|---|---|---|
| Portada | 97 | 100 | 100 | 100 | 2.6 s | 0 | 60 ms |
| Abogado tributario Lima | 99 | 100 | 100 | 100 | 2.1 s | 0 | 0 ms |
| Defensa ante SUNAT | 99 | 100 | 100 | 100 | 2.1 s | 0 | 0 ms |
| Devolución de impuestos | 99 | 100 | 100 | 100 | 2.0 s | 0 | 0 ms |
| Defensa SUNAFIL | 99 | 100 | 100 | 100 | 2.1 s | 0 | 0 ms |
| Derecho societario | 99 | 100 | 100 | 100 | 2.1 s | 0 | 0 ms |
| Abogado aduanero | 99 | 100 | 100 | 100 | 2.1 s | 0 | 0 ms |
| Servicios contables | 99 | 100 | 100 | 100 | 2.1 s | 0 | 0 ms |
| Política de privacidad | 99 | 100 | 100 | 100 | 2.0 s | 0 | 0 ms |

En perfil de escritorio la portada obtiene 100 en las cuatro categorías, con LCP de 0.6 s.
Todos los objetivos pedidos se superan: rendimiento 90+, accesibilidad 95+, buenas prácticas 95+,
SEO 95+, LCP bajo 2.5 s salvo la portada en móvil simulado con red lenta (2.6 s, por el retrato del
hero), CLS 0 e INP muy por debajo de 200 ms.

### Responsive
Las nueve páginas se cargaron en 320, 375, 390, 768, 1024 y 1440 px: **sin desbordamiento horizontal
en ningún ancho** y sin errores de consola. Se corrigió un desbordamiento de 12 px en la sección de
contacto a 320 px, causado por el correo largo en una celda de grid sin `min-width: 0`.

### Pruebas funcionales
Menú móvil: abre y cierra, cubre la pantalla, `aria-expanded` correcto, Escape, clic exterior y
selección de enlace lo cierran, bloquea y restablece el scroll, el foco entra al panel y vuelve al
botón. Teclado: el primer tabulador enfoca "Saltar al contenido" y el salto funciona. Tema: conmuta en
ambos sentidos y persiste tras recargar. Formulario: marca los campos inválidos, lleva el foco al
primero, anuncia el error, limpia el estado al corregir, envía a la API con la Access Key, el canal
elegido y el correo de respuesta, y muestra estado final. Los 15 enlaces internos responden 200.
Todos los controles táctiles miden 44 px o más.

### HTML y datos estructurados
`html-validate` con el conjunto recomendado: **sin errores en las nueve páginas**. Se corrigieron un
`id` duplicado en el formulario, un atributo `for` redundante, el doctype en minúsculas y el espacio
en el número de teléfono. El JSON-LD de las nueve páginas es sintácticamente válido y cada grafo
declara entre cinco y siete nodos correctamente enlazados por `@id`.

### Búsquedas de comprobación
No existe ninguna aparición de `REEMPLAZAR-DOMINIO.com`, de "Vista previa" ni del número 944 500 769
del estudio. El único teléfono publicado es el 994182590, en tres formatos coherentes:
`tel:+51994182590`, `wa.me/51994182590` y el texto visible. (Actualizado el 12/12/2026: el número anterior 944256912 se reemplazó por 994182590 en todo el sitio.)

### Lo que no pude probar aquí
El envío real del formulario. Mi entorno bloquea la salida hacia `api.web3forms.com`, de modo que la
prueba confirma que la petición sale con los datos correctos, pero no que el correo llegue. **Esa
prueba tienes que hacerla tú después de publicar.**

---

## 4. Información que requiere tu confirmación

1. **Formato del teléfono.** Pediste conservar 944256912 y a la vez eliminar "944 256 912", que es el
   mismo número con espacios. Interpreté que la eliminación se refería al número antiguo del estudio
   (944 500 769), que ya no aparece. El número se muestra sin espacios, tal como lo escribiste. Si
   prefieres verlo agrupado, dímelo y lo cambio en un minuto.
2. **Dirección.** Se publica Av. La Paz 1150, San Miguel, Lima como única oficina. Las sedes de
   Miraflores y Chilca ya no aparecen. Confirma que es correcto.
3. **Resultados de casos.** Los cuatro casos describen la situación y la actuación, sin desenlace.
   Cada uno tiene un comentario en el HTML indicando dónde insertar el resultado. Necesito los
   resultados reales, en versión anónima, para completarlos.
4. **Correo de destino del formulario.** Hoy llega al correo que registraste en Web3Forms. Si quieres
   que llegue a `ctolentino@tolentinoyasociados.pe`, se cambia en el panel, sin tocar el código.
5. **Vínculo con el estudio.** La web se presenta como marca personal y menciona el estudio como dato
   de trayectoria en el pie y en los datos estructurados, sin logotipo ni identidad de la firma.
   Si prefieres más o menos presencia del estudio, se ajusta.
6. **Plazos citados.** Los plazos de veinte y quince días hábiles corresponden al Código Tributario y
   son estables. En materia SUNAFIL y aduanera preferí no publicar cifras concretas, porque el régimen
   ha variado y prefiero no arriesgar un dato desactualizado en tu web. Si quieres incorporarlos,
   pásame los que uses habitualmente y los agrego con su base legal.
7. **Fotografía adicional.** Sigue habiendo una sola imagen. Una foto de trabajo real, en oficina o
   audiencia, para la sección de trayectoria mejoraría bastante la página.
8. **IPDGE.** Aparece en la línea de tiempo como institución que diriges. Si quieres una página o un
   bloque propio para el instituto, es una decisión aparte.

---

## 5. Pendientes técnicos que dependen del dominio

- Reemplazar nada: el dominio `carlostolentino.pe` ya está en canonical, Open Graph, sitemap,
  robots y datos estructurados. **Solo funciona correctamente cuando el dominio apunte al sitio.**
  Mientras uses la dirección temporal de Vercel, los canonical seguirán señalando al dominio final,
  que es justo lo que se quiere para no fragmentar la indexación.
- Verificar la propiedad en Search Console y enviar el sitemap.
- Restringir la Access Key de Web3Forms al dominio, si activas el plan que lo permite.
- Decidir si se instala analítica.
