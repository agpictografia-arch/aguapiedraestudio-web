# CLAUDE.md — aguapiedraestudio.app

Sitio estático (HTML/CSS/JS sin build) de las apps de Aguapiedra Estudio. Dominio en `CNAME`.

## Check

`python scripts/check.py` dice si el sitio pasa o no pasa (sale con 0 o con 1): enlaces y anclas, canonical, hreflang, sitemap, Analytics, tokens del App Store, reglas de Rams v2 y archivos internos excluidos. Correrlo antes de cada commit. Después de publicar, `python scripts/check.py --prod`. Si cambia una regla de este archivo, cambia también en el script.

## Hosting (09-nov-2026, OK de Tony)

- Se sirve desde **Vercel**, proyecto `aguapiedraestudio-web` (equipo Aguapiedra Estudio, Hobby), conectado a este repo: push a `main` = deploy de producción. GitHub Pages ya no recibe tráfico (los A/AAAA de GitHub y el CNAME `www` se borraron del DNS de Vercel); `CNAME` se queda en el repo solo como respaldo para volver atrás.
- `vercel.json`: `trailingSlash: true` (mismas URLs que en GitHub Pages). `www` redirige al dominio principal.
- **Vercel Web Analytics** (sin cookies): script `/_vercel/insights/script.js` en las 4 páginas del estudio, en todas las de Picot y en la landing de Marelle. No se pone en las páginas legales de Mend ni de Marelle. Página nueva del estudio, de Picot o de la landing de Marelle = agregar el script.
- **IndexNow:** clave en `9fcaa630bbd44705907cbc128509558c.txt` (raíz, no borrar). Tras publicar páginas nuevas o cambios, avisar con `https://api.indexnow.org/indexnow?url=<url>&key=<clave>`.
- DNS: no tocar MX, TXT (SPF, `apple-domain`, `_dmarc`) ni `sig1._domainkey`: son el correo de iCloud.

## Estudio: portada, `/companies/` y `/empresas/` (29-nov-2026)

- Todo lo que produce Aguapiedra como estudio lleva la línea Dieter Rams: `estudio.css` (Archivo de Google Fonts, retícula de 12 columnas, rojo del logo `#ED1C24` como único acento; `#C8141B` para texto pequeño). Las páginas de cada app conservan su marca.
- Logo: `img/aguapiedra-logo.svg`, convertido de `C:\Diseño\AGUAPIEDRA ESTUDIO\logo aguapiedra.pdf`. No redibujar.
- Portada: primero el estudio que hace apps (titular "An independent studio that makes iOS apps.", primera sección Apps); empresas en segundo lugar (Tony 29-nov). No invertir esa jerarquía.
- Todo lo del estudio va en inglés y español (Tony 29-nov): portada `/` (EN) y `/es/` (ES); `/companies/` (EN) y `/empresas/` (ES), con hreflang entre cada par. Página nueva del estudio = sus dos idiomas. Brief: `docs/briefs/empresas.md`. Voz del estudio, nunca primera persona; contacto hello@, sin teléfono.
- No nombrar clientes ni proyectos confidenciales; el sistema de inteligencia de medios y redes va sin nombre ni cliente. Atrama, autorizado por su cliente (Tony 29-nov). Sin marcas de empleos anteriores de Tony.
- `.vercelignore` deja fuera de la web `CLAUDE.md`, `STATUS.md`, `docs/`, `scripts/` y `.claude/`. Archivo interno nuevo = revisar que no se publique.

## Gates de Tony

- **G2, no se construye sin brief aprobado:** antes de una tarea de Frente «Build · Code», leer por MCP la fila del proyecto en Notion › Proyectos. Si Fase ≠ Build o «Brief aprobado» está vacío, no construir: abrir o reusar la fila «Aprobar Brief de arranque (G2) · Aguapiedra Estudio · Web» en Esperando a Tony y detenerse. No aplica a mantenimiento del método (Frente «Legal · Admin»).
- **Push o merge a `main` = publicar la web.** Solo con OK explícito de Tony y solo textos ratificados por él.
- Ramas de trabajo (`estudio/...`, `picot/...`) se pueden empujar; no publican.

## Picot (`/picot/`)

- Páginas: `/picot/` (EN), `/picot/es/` (ES), `/picot/ja/` (JA, solo la página de producto; tipografía IBM Plex Sans JP vía `html:lang(ja)` en `picot.css`), `/picot/c2c-calculator/` (EN), `/picot/es/calculadora-c2c/` (ES), `/picot/count-rows/` (EN), `/picot/es/contar-hileras/` (ES), `/picot/crochet-rows/` (EN, guía solo de crochet; copy ratificado por Tony el 09-nov-2026), `/picot/support/`, `/picot/privacy/`.
- Copy: viene de la ficha aprobada del App Store; el texto nuevo (titular, "lo que Picot es y no es", calculadora C2C) lo ratificó Tony el 19-oct-2026. No agregar afirmaciones sin fuente (ratings, rankings, "#1", funciones que la app no tiene).
- Estilo compartido: `picot/picot.css` (acento bronce `#8A5200` claro / ámbar `#F7A81B` oscuro; Newsreader y Martian Mono de Google Fonts, Martian Grotesk alojada en `picot/fonts/`). Mismo sistema que la app (`tejido/docs/03-decision-color-de-acento.md`).
- Calculadora C2C: `picot/c2c.js` implementa la regla de `tejido/docs/modelo-dominio-tejido.md` §4.3. Si cambia la regla en la app, cambia aquí; casos de prueba: 3×3 y 5×3 de esa sección.
- Enlaces al App Store: `https://apps.apple.com/[mx/]app/apple-store/id6801272272?pt=129049158&ct=<token>&mt=8`. Tokens: `web-picot-en`, `web-picot-es`, `web-c2c-en`, `web-c2c-es`, `web-support-en`, `web-support-es`, `web-guide-en`, `web-guide-es`, `web-guide-crochet-en`, `web-picot-ja`. Un token por página; no reutilizar.
- Guía "cómo contar hileras" (`count-rows` / `contar-hileras`): destino del DM automático de Instagram por palabra clave. Texto ratificado por Tony el 28-oct-2026.
- Insignia del App Store: solo la oficial de Apple (marketing tools), sin modificar. Nada de botones con el logo de Apple hechos a mano.
- Imágenes: solo capturas reales de la app dentro de las carcasas oficiales de Apple (`picot-motion/public/carcasas`, medidas en `src/devices.tsx`), en `picot/img/*.webp`. Nada generado con IA que muestre la app o el reloj.
- Identidad pública: solo "Aguapiedra Estudio". Sin el nombre de Tony ni el país en ninguna página (decisión de Tony, 19-oct-2026).
- `llms.txt`, `sitemap.xml` y `robots.txt` en la raíz: al agregar o mover una página, actualizarlos.
- `google3e65d2da1e3dce11.html` en la raíz verifica Google Search Console (propiedad `https://aguapiedraestudio.app/`, cuenta ag.pictografia@gmail.com). No borrarlo.

## Marelle (`/marelle/`) y `/consumer-health-data/`

- Páginas: `/marelle/privacy/` y `/marelle/support/` (EN arriba, ES abajo, una URL cada una) y `/consumer-health-data/` (nivel estudio, solo EN, sin nombrar ninguna app; link propio en la raíz con el texto exacto "Consumer Health Data Privacy Policy").
- Texto fuente: subpágina «Marelle — Privacidad y Soporte (v3)» de la ficha de Marelle en Notion, OK de Tony 28-oct-2026 17:05. Cualquier cambio de texto sale de esa subpágina, con OK de Tony.
- Responsable en las tres: solo «Aguapiedra Estudio», sin nombre de Tony ni país (Tony 28-oct-2026; sigue la regla de identidad pública, sin la excepción de Mend).
- Estilo: Privacidad y Soporte con la marca de Marelle (colores de `marelle/design/tokens.json`, Figtree alojada en `marelle/fonts/` con su `OFL.txt`, ícono en `marelle/img/`; Tony 28-oct). `/consumer-health-data/` neutral, sin marca de ninguna app.
- Landing (publicada al lanzamiento, Tony 24-nov-2026): `/marelle/` (EN) y `/marelle/es/` (ES), páginas fijas con hreflang, construidas desde el prototipo aprobado por Tony (29-oct, colores 12-nov), sin texto nuevo. Fuente del prototipo: rama `marelle/prototipo-web`. Marelle ya está en la raíz, `sitemap.xml` y `llms.txt`.
- Enlaces al App Store: `https://apps.apple.com/[mx/]app/apple-store/id6820226177?pt=129049158&ct=<token>&mt=8`. Tokens: `web-marelle-{en|es}-{nav|hero|plans}`. Insignia oficial de Apple en `marelle/img/`.
- Vercel Web Analytics (sin cookies) en `/marelle/` y `/marelle/es/` (Tony 24-nov-2026). No en `/marelle/privacy/` ni `/marelle/support/`.

## Mend (`/mend/`)

- Páginas: `/mend/privacy/` y `/mend/terms/` (ES), `/mend/en/privacy/` y `/mend/en/terms/` (EN). Política y Términos de la app Mend, ratificados por Tony el 22-oct-2026 (texto fuente en el repo `mend-legal`, rama `mend-1.3.0`).
- **Excepción a la regla de identidad pública** (Tony, 22-oct-2026): en las páginas legales de Mend va el nombre de Tony como responsable, porque la ley mexicana de datos personales lo exige; junto a él va "Aguapiedra Estudio". Sin país. Fuera de lo legal, la regla general sigue.
- `legal.mymend.app` (repo `mend-legal`) redirige aquí; no se borra: la 1.2.1 publicada enlaza a esas URLs.
- Contacto de Mend: `support@mymend.app` (decisión del 9-oct-2026).
