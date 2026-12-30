# STATUS — aguapiedraestudio-web

Actualizado: 30-dic-2026

## En curso
- **Web del estudio a Rams v2** (Notion › Tareas «Web del estudio: pasar a la línea Rams v2»). Construida en la rama `estudio/rams-v2`, sin publicar.
- Falta: Tony revisa la vista previa de Vercel en móvil y escritorio, y da OK para el merge a `main` (publica). Límite: 31-dic-2026.

## Producción
- `main` en `30d5dbe`. Las 4 páginas del estudio siguen en la versión del 29-nov.

## Verificado en la rama
- `npx impeccable detect index.html es/index.html companies/index.html empresas/index.html`: 0 `hero-eyebrow-chip`, `kicker-above-heading`, `numbered-section-labels` y `low-contrast`.
- Siguen 4 `cramped-padding` (falso positivo: la primera fila no tiene borde) y 2 `shape-assembled-illustration` (la animación de pasos); el brief no los pide.
- Animación de pasos: recorre los 4 pasos y con movimiento reducido queda fija en el estado final.

## Fuera del brief, por decidir
- Punto medio en etiquetas («iOS · Salud») y en el paso de la animación.
- «HOY» y «DESPUÉS» en mayúsculas espaciadas dentro de la animación.
- Imágenes para compartir (`img/og/`): la de empresas trae la etiqueta en mayúsculas que se quitó de la página.
- Fondo crema `#F4F3EF`; los documentos Rams v2 usan blanco.
