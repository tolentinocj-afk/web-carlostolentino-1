# carlostolentino.pe

Sitio estático de Carlos Tolentino Béjar, abogado (CAL 99302) y contador público colegiado
(CCPL 47524). HTML, CSS y JavaScript puros, sin framework y sin proceso de compilación.

## Estructura

```
index.html                          Portada
abogado-tributario-lima/            Página de servicio
defensa-ante-sunat/                 Página de servicio
devolucion-de-impuestos/            Página de servicio
defensa-sunafil/                    Página de servicio
derecho-societario/                 Página de servicio
abogado-aduanero/                   Página de servicio
servicios-contables-empresas/       Página de servicio
sobre-mi/                           Historia, formación y credenciales
herramientas-gratis/                Calculadoras y modelos (ver abajo)
politica-de-privacidad/             Política de privacidad
assets/css/styles.css               Hoja de estilos única
assets/js/main.js                   JavaScript de la página
assets/css/asistente.css            Estilos del asistente (carga diferida)
assets/js/asistente/                Asistente virtual Sol (módulos ES)
api/chat.js  api/agenda.js          Funciones serverless del asistente
api/_prompt.js                      Prompt de sistema, solo servidor
assistant/knowledge.json            Base de conocimiento aprobada, editable
assistant/system-prompt.md          Copia legible del prompt, no se publica
assets/images/                      Retrato (AVIF, WebP, JPG), imagen social, iconos
assets/fonts/                       Source Serif 4 e Inter Tight (woff2 variables)
robots.txt  sitemap.xml  manifest.webmanifest  llms.txt  vercel.json
.env.example                        Nombres de las variables de entorno, sin valores
ASISTENTE.md                        Operación y configuración del asistente
_original/index-original.html       Copia del sitio anterior, tal como estaba
_original/build.py                  Generador de las páginas (opcional, ver abajo)
```

Cada página de servicio vive en su propia carpeta con `index.html`, de modo que la URL queda
limpia: `carlostolentino.pe/defensa-ante-sunat/`.

## Cómo editar

Para cambios pequeños, edita directamente el `index.html` que corresponda. Ten en cuenta que
la cabecera, el menú y el pie se repiten en las once páginas: si cambias un dato de contacto,
cámbialo en todas.

Para cambios que afecten a todas las páginas a la vez conviene usar el generador:

```bash
python3 _original/build.py     # ejecutar desde la raíz del proyecto
```

Reescribe las once páginas más `robots.txt`, `sitemap.xml`, `manifest.webmanifest` y `llms.txt`
a partir de un solo archivo de contenido. Ahí están centralizados el teléfono, el correo, la
dirección, la fecha de revisión y la Access Key del formulario. La vigencia de la política de
privacidad tiene su propia variable (`PRIVACIDAD_TXT`) y no cambia con la fecha de revisión. No modifica el CSS ni el JS.

## Herramientas gratis (agregar o quitar recursos)

La página `/herramientas-gratis/` se arma sola a partir de un único archivo:
`herramientas-gratis/herramientas.json`. Para agregar una calculadora, un modelo o un enlace
no hay que tocar ningún HTML:

1. En GitHub, abre `herramientas-gratis/herramientas.json` y pulsa el lápiz (Edit).
2. Copia un bloque `{ ... }` del grupo que corresponda, pégalo con una coma antes y cambia los datos:
   - Enlace (calculadora, video, página): `"sigla"`, `"nombre"`, `"descripcion"`, `"url"`.
   - Documento descargable: en lugar de `"url"`, usa `"archivos": [{ "etiqueta": "PDF", "url": "..." }]`.
   - Opcional: `"nuevo": true` muestra la etiqueta "Nuevo".
3. Cambia `"actualizado"` a la fecha del día (formato AAAA-MM-DD).
4. Pulsa **Commit changes** en la rama `main`. Vercel publica el cambio en uno o dos minutos.

Para crear un grupo nuevo, copia un bloque completo de `"grupos"`. Si el JSON queda mal escrito
(una coma de más o de menos), la página muestra un aviso con el WhatsApp en lugar de la lista:
revisa el archivo en https://jsonlint.com antes de guardar.

## Publicar en GitHub y Vercel

1. **Repositorio.** En github.com, *New repository*, nombre sugerido `carlostolentino-pe`.
   No agregues README ni .gitignore desde GitHub, ya están aquí.
2. **Subida.** *Uploading an existing file* y arrastra el **contenido** de esta carpeta
   (no la carpeta comprimida). `index.html` debe quedar en la raíz del repositorio.
3. **Despliegue.** En vercel.com, *Add New* → *Project* → importa el repositorio.
   Framework Preset: **Other**. Build Command y Output Directory vacíos. *Deploy*.
4. **Dominio.** Proyecto → *Settings* → *Domains* → agrega `carlostolentino.pe` y `www.carlostolentino.pe`.
   Copia en tu proveedor de DNS los registros que Vercel indique (un registro `A` para el dominio
   raíz y un `CNAME` para `www`). El certificado SSL lo emite Vercel automáticamente.
   Configura la redirección de `www` al dominio raíz, o al revés, pero elige uno solo como canónico:
   el sitio ya declara `https://carlostolentino.pe` como canónico en todas las páginas.

`vercel.json` ya trae las cabeceras de seguridad (HSTS, CSP, `X-Content-Type-Options`,
`Referrer-Policy`, `Permissions-Policy`) y el caché de un año para `/assets/`. La compresión
Brotli y Gzip la aplica Vercel de forma automática.

## Google Search Console y Bing

1. **Search Console.** search.google.com/search-console → *Agregar propiedad* → *Dominio* →
   `carlostolentino.pe`. Verifica con el registro TXT que te indique, en el mismo panel DNS.
2. **Sitemap.** En Search Console, *Sitemaps* → envía `https://carlostolentino.pe/sitemap.xml`.
3. **Bing.** bing.com/webmasters permite importar la propiedad directamente desde Search Console,
   que es el camino más corto. Envía también ahí el sitemap.
4. Revisa *Resultados enriquecidos* en Search Console a los pocos días: las páginas declaran
   `FAQPage`, `Service` y `BreadcrumbList`, y deberían aparecer reconocidos.

## Analítica

El sitio no incluye ningún script de analítica, por decisión: mantiene el rendimiento alto y evita
el aviso de cookies. Si quieres medir, dos opciones:

- **Vercel Web Analytics.** Se activa desde el panel del proyecto, en *Analytics*. Es la opción más
  simple y no usa cookies. Requiere añadir el script que el propio panel indica.
- **Google Analytics 4.** Implica cookies de terceros, banner de consentimiento y ampliar la CSP
  de `vercel.json` para permitir `googletagmanager.com`. Solo si realmente vas a usar los datos.

## Formulario de consulta

Funciona con Web3Forms, con la Access Key `c8adfba4-8d2b-4cdb-b368-1652ff09aaf6` ya insertada.
Las consultas llegan al correo registrado en el panel de Web3Forms.

Después de publicar, envía una consulta de prueba y confirma que llega (revisa también spam).
Para cambiar el correo de destino no hace falta tocar el código: se cambia en el panel de Web3Forms.

Recomendado en el panel de Web3Forms, una vez que el dominio esté activo:

- **Restringir el formulario a `carlostolentino.pe`** para que la clave no pueda usarse desde otro
  sitio. En el plan gratuito esta opción no está disponible; si te llega spam, es la primera razón
  para considerar el plan de pago.
- **Activar un captcha.** El formulario ya trae un campo trampa (honeypot) invisible y bloqueo de
  envíos duplicados, que detienen a los robots simples. Para protección real frente a spam
  automatizado, Web3Forms permite integrar hCaptcha o Cloudflare Turnstile: requiere obtener la
  clave del proveedor, añadir el widget al formulario y activarlo en el panel.

Si el envío falla, el formulario no pierde la consulta: muestra los botones "Enviar por WhatsApp"
y "Enviar por correo" con los datos del visitante ya redactados.

## Asistente virtual (Sol)

Todas las páginas llevan un asistente virtual en el widget flotante de la esquina. Escucha la
consulta, la califica con dos a cinco preguntas, resume, orienta con prudencia y propone una
reunión o deriva a una persona.

**Funciona desde el primer día sin configurar nada.** Sin proveedor de IA y sin agenda atiende con
su guion propio y deriva a WhatsApp. Las credenciales solo amplían lo que puede hacer.

Para responder preguntas libres hace falta `AI_PROVIDER` y `AI_API_KEY`; para mostrar horarios
reales, `BOOKING_PROVIDER`, `CALCOM_API_KEY` y `CALCOM_EVENT_TYPE`. Todas se cargan en Vercel como
variables de entorno: **Project → Settings → Environment Variables**. Nunca en el repositorio y
nunca en el navegador. Los nombres están listados sin valores en `.env.example`.

Los textos que puede decir se editan en `assistant/knowledge.json` y no requieren reconstruir el
sitio. El detalle completo —prompt, base de conocimiento, privacidad, pruebas y pendientes— está en
`ASISTENTE.md`.

## Ver el sitio en tu computadora

Las rutas son absolutas, así que necesita un servidor local:

```bash
python3 -m http.server 8000
```

Luego abre `http://localhost:8000`.
