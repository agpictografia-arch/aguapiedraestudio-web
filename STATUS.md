# STATUS — aguapiedraestudio-web

Actualizado: 30-dic-2026. Solo estado técnico; los pendientes viven en Notion › Tareas.

## Producción
- Vercel, proyecto `aguapiedraestudio-web`: cada push a `main` publica. Versión en vivo: la punta de `origin/main`.
- Las 4 páginas del estudio (`/`, `/es/`, `/companies/`, `/empresas/`) están en Rams v2 desde el 30-dic-2026 (`d50c2cd`). El cierre (imágenes para compartir, etiquetas y filas de proyectos) va en el commit «Web del estudio: cierre de Rams v2».
- `www` redirige al dominio principal. Archivos internos en 404.

## Check
- `python scripts/check.py`: pasa, 23 páginas. Con `--prod` revisa también el sitio en vivo.
- Avisos conocidos: `/picot/privacy/` y `/picot/support/` no tienen `canonical`.
- `npx impeccable detect` en las 4 páginas del estudio: quedan 4 `cramped-padding` (falso positivo: la primera fila no tiene borde) y 2 `shape-assembled-illustration` (la animación de pasos).

## Ramas sin integrar
- `marelle/prototipo-web`: fuente del prototipo de la landing de Marelle; se conserva.
- `picot/modelo-prueba-7d`: sin integrar a `main`.
