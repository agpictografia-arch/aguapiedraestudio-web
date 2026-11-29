---
slug: empresas
status: draft
source: Notion Tareas · "Web: página /empresas en español en aguapiedraestudio.app" (29-nov-2026) + decisiones de Tony en Code (29-nov-2026)
owner: Tony (qué) · Code (cómo)
---

## goal
Convertir aguapiedraestudio.app en un mini sitio del estudio: atractivo y conciso, que explique qué hace Aguapiedra y qué puede hacer por las empresas. Incluye lo que ya existe (apps y sus documentos). Dirección para one-pagers, cotizaciones y correos.

## scope
- Nueva `/empresas/` (ES) y `/companies/` (EN): IA aplicada a la operación.
- Portada `/` (EN) rediseñada con logo y línea Dieter Rams; enlace visible a `/empresas/`.
- Línea Rams = todo lo que Aguapiedra produce como estudio. Las páginas de cada app conservan su marca propia.

## content (/empresas/)
- Título: Inteligencia artificial aplicada a la operación.
- Voz: el estudio (no primera persona). Copy final lo ratifica Tony antes de publicar.
- Qué hacemos: diagnóstico de procesos; modelos y automatizaciones (predicción de demanda y resurtido, análisis diario de información, flujos entre sistemas); herramientas a la medida (tableros y aplicaciones que opera el equipo).
- Cómo trabajamos: 4 pasos del one-pager (entender la operación · elegir proceso con retorno medible y fijar línea base · construir y comparar con datos reales · dejarlo operando con soporte).
- Lo que ya construimos: Picot, Marelle, Mend (enlaces a sus páginas), Atrama (escritorio, expedientes clínicos), análisis diario de medios para una agencia (sin nombre).
- Contacto: hello@aguapiedraestudio.app. Sin teléfono.

## constraints
- No romper URLs existentes (raíz, /picot/*, /marelle/*, /mend/*, /consumer-health-data/, archivos de verificación).
- Hosting: Vercel (push a `main` = producción, gate de Tony). No mover.
- Sin nombrar proyectos o clientes confidenciales (lista en la tarea de Notion, no se copia aquí).
- Sin marcas de empleos anteriores (Ferrero, Kellogg's, Hasbro): no son clientes del estudio.
- Logo: `C:\Diseño\AGUAPIEDRA ESTUDIO\logo aguapiedra.pdf` → SVG en el repo. Rojo #ED1C24 único acento; Archivo; retícula estricta.
- Técnico: `lang="es"`, title/description, canonical, hreflang si aplica, Open Graph, schema Organization, sitemap.xml, llms.txt, Vercel Analytics, aviso IndexNow tras publicar.

## decisions (Tony, 29-nov-2026)
1. Identidad: solo "Aguapiedra Estudio", sin nombre de Tony ni país. Sin sección "Quién está detrás" personal.
2. Atrama: nombrarlo autorizado por su cliente.
3. Proyecto de monitoreo: mención genérica sin nombre ("análisis diario de medios para una agencia").
4. Versión EN: sí, en `/companies/`, con hreflang entre ambas.
5. Público: "empresas", no "negocios": la oferta supone equipo, procesos y datos. Concepto central: IA aplicada a la operación.

## open_questions
1. Web de Ludesc: ¿autoriza aparecer como trabajo del estudio? Hasta confirmar, no se incluye.

## done_when
- /empresas/ y la portada nueva en una rama, vista previa de Vercel revisada por Tony en móvil y escritorio.
- Todas las URLs de constraints responden 200.
- Copy ratificado por Tony; merge a `main` solo con su OK.
