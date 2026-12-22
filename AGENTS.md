<!-- BEGIN:nextjs-agent-rules -->

## This is NOT the Next.js you know

This version has breaking changes — APIs, conventions, and file structure may all differ from your training data. Read the relevant guide in `node_modules/next/dist/docs/` (resolved from this file's directory; in monorepos the `next` package may not be visible from the repo root) before writing any code. Heed deprecation notices.

This block is written and re-added by `next dev` — verify at `node_modules/next/dist/server/lib/generate-agent-files.js`. Removing it from a diff only re-creates the uncommitted change; committing it with your work keeps the tree clean.

<!-- END:nextjs-agent-rules -->

## Contexto del proyecto

- Este repositorio es solo la web y es **público**: acá no van costos, márgenes, presupuestos, datos de clientas ni notas del negocio.
- El plan, las decisiones y la campaña de publicidad están en el repositorio privado `AgustinYllanesColo/Emprendimiento-s`.
  Antes de tocar precios, combos o textos de venta, sumalo a la sesión y leé `CLAUDE.md`, `ESTADO.md` y `web/README.md` de ahí.
- El código de producción está en `claude/video-upload-skills-wtuqo8`, no en la rama por defecto. Los cambios van por pull request a esa rama
  y, después de mergear, hay que promover el deploy en Vercel: no se publica solo.
- El maquillaje y los combos que se ven en la web salen de la base (`bfnails.settings`, clave `makeup`), no de
  `lib/data/makeup.ts`: ese archivo es el valor inicial.
