# Guía para integrar el CSS y el JS nuevos

## Dónde va cada cosa
- **CSS global / tokens:** `src/styles/global.css` (se carga desde `src/layouts/Base.astro`). Variables en `:root`.
- **JS del sitio:** `src/scripts/site.ts` (menú, aparición al hacer scroll, video diferido, contador, formularios, medición) y `src/scripts/track.ts` (eventos a GTM). Se importan una sola vez desde `Base.astro`.
- **Fuentes:** se instalan con `@fontsource` (hoy Inter). Cambiar en `global.css`; no cargar desde Google Fonts (privacidad y CSP).
- **Imágenes optimizadas:** `src/assets/` con `<Image>` o `<Picture>`. Lo que va tal cual: `public/`.

## Estilos provisionales (los que se reemplazan)
Cada componente trae un bloque `<style>` mínimo, solo para que se vea ordenado. Se pueden borrar o sustituir sin tocar el HTML:
`Header`, `Footer` (este ya sigue el diseño final), `Hero`, `Logos`, `Contador`, `Faq`, `Prosa`, `Bloques`, `CtaAgenda`, `PageHero`, `FormField`, `TarjetaArticulo`, `Testimonios`, `Newsletter` (sin uso), `Consent`, y las páginas `agenda`, `blog/[slug]`, `blog/index`, `contacto`, `agencia`, `casos-de-exito`, `academia/*`, `recursos/*`.
Regla: un componente = sus clases. Si el CSS nuevo trae clases propias, se cambian los nombres en el componente, no al revés.

## Atributos `data-` que usa el JS (no quitar ni renombrar sin cambiar `site.ts`)
| Atributo | Para qué |
|---|---|
| `data-header`, `data-burger`, `data-menu` | Header que se oculta al bajar y menú móvil |
| `data-reveal`, `data-hero-title` | Animaciones de entrada (respetan `prefers-reduced-motion`) |
| `data-lazy-video` | Video que carga solo al entrar en pantalla |
| `data-contador`, `data-cifra`, `data-total`, `data-count` | Contador del home |
| `data-lead-form`, `data-estado`, `data-ok`, `data-redirect` | Formularios hacia `/api/lead` con mensaje de éxito o error |
| `data-track="nombre"` | Botón o enlace que envía `cta_click` a GTM |
| `data-consent`, `data-consent-yes/no/open` | Banner de cookies |
| `data-paso`, `data-sig`, `data-atras`, `data-error`, … | Flujo de la agenda (`src/pages/agenda/index.astro`) |

## Reglas para que siga limpio
- Animaciones: solo con `data-reveal` o con Motion mini en `site.ts`. Nada de bucles `requestAnimationFrame` propios ni librerías duplicadas.
- Respetar `prefers-reduced-motion`: el contenido debe verse completo sin JS.
- Un solo `.btn` (está en `global.css`).
- Nada de estilos en línea (`style=""`) ni `onclick=` en el HTML.
- Antes de entregar: `npm run build` y `npm run check` sin errores.

## Comandos
- `npm run dev` (desarrollo) · `npm run build` · `npm run preview` · `npm run check` (tipos).
- Node 22 con `nvm use 22`.
