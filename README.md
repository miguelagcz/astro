# Flova Media — esqueleto Astro (home)

Prueba de concepto de la home migrada de HTML/CSS/JS a Astro. Contenido tomado de `index.html` del repo `miguelagcz/version`.

## Correr
```bash
npm install
npm run dev      # http://localhost:4321
npm run build    # genera dist/
npm run preview
```
Requiere Node >= 22.23.

## Estructura
```
src/layouts/Base.astro      head, SEO, JSON-LD, Consent Mode + GTM (solo si PUBLIC_GTM_ID existe)
src/components/             Header, Hero, Problema, Servicios, Garantia, Testimonios, Faq, Newsletter, Footer
src/data/*.json             testimonios y FAQ (contenido separado del diseño)
src/scripts/site.ts         TODO el JS del sitio (~4 KB gzip): header, menú, video lazy, reveals, formulario
src/styles/global.css       un solo CSS base; cada componente trae su <style> con scope
functions/api/lead.ts       Cloudflare Pages Function: oculta el webhook de Make + honeypot + Turnstile
public/_headers             cabeceras de seguridad (CSP en modo "report-only")
public/_redirects           aquí migran las reglas del .htaccess
public/video/               vesn-720.mp4 (0.8 MB, antes 25.5 MB) + poster
```

## Qué reemplaza de la versión actual
| Antes | Ahora |
|---|---|
| 15 CSS (~560 KB), 26% duplicado | 1 CSS global + estilos por componente (~2 KB gzip en la home) |
| 8 JS con la misma lógica copiada | 1 módulo (`site.ts`) |
| 4 bucles `requestAnimationFrame` para carruseles | Marquee en CSS puro (pausa con hover, respeta `prefers-reduced-motion`) |
| `section { opacity: 0 }` hasta que corre JS | El contenido es visible sin JS; JS solo mejora |
| FAQ con modal + JS | `<details>` nativo |
| Font Awesome completo desde CDN | Sin íconos externos (añadir SVG inline cuando hagan falta) |
| PNG sin lazy ni dimensiones | `<Picture>` AVIF/WebP, `srcset`, `width/height` |
| Video de 25.5 MB al cargar | 0.8 MB, solo se descarga al llegar a la sección |
| Webhook de Make en el HTML público | Detrás de `/api/lead` (secreto en variables de entorno) |
| Solo HSTS | `_headers` con nosniff, frame-ancestors, Referrer-Policy, CSP report-only |

## Pendientes antes de producción (decisiones)
- Rotar el webhook de Make y configurar `MAKE_WEBHOOK_URL` (y `TURNSTILE_SECRET`) en Cloudflare Pages.
- Banner de consentimiento (vanilla-cookieconsent) conectado a Consent Mode v2; definir `PUBLIC_GTM_ID`.
- Se omitió a propósito el texto automático "quedan pocos lugares para [mes]": decidir si refleja cupos reales.
- Faltan: resto de páginas, blog (Content Collections), páginas legales, `/agenda` (formulario multipaso) y las redirecciones del `.htaccess`.
- La FAQ está resumida (4 de 7 preguntas); pegar el texto completo en `src/data/faq.json`.
- Animaciones: usa `motion/mini` (~2–3 KB). Para efectos complejos añadir GSAP solo en la sección que lo necesite.

## Nuevo mapa del sitio (migración completa)
- Blog: `src/content/blog/*.md` (39 artículos migrados con `tools/migrate_blog.py`) → `/blog`, `/blog/<slug>`, `/blog/categoria/<servicio>`.
- Servicios: `/facebook-ads`, `/google-ads`, `/seo`, `/diseno-web` (texto migrado en `src/data/paginas/*.json`), `/cro` (placeholder).
- Pendiente de contenido (marcado con `PENDIENTE` en el código): `/cro`, `/casos-de-exito`, lecciones y manuales de `/academia`, PDF de `/recursos/*`.
- Formularios → `functions/api/lead.ts` (oculta el webhook). Variables: `MAKE_WEBHOOK_URL`, `TURNSTILE_SECRET`, `PUBLIC_GTM_ID`.
- Redirecciones 301: `public/_redirects`. Headers: `public/_headers` (CSP en modo reporte).


## Integrar CSS y JS nuevos
Ver `docs/GUIA-INTEGRACION.md`.
