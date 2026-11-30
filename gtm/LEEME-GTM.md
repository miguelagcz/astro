# GTM listo: solo rellenas 5 datos

El código del sitio ya envía los eventos y gestiona el consentimiento (Consent Mode v2). Falta lo que solo tú tienes:

| # | Dato | Dónde se pone |
|---|------|---------------|
| 1 | ID del contenedor `GTM-XXXXXXX` | Variable `PUBLIC_GTM_ID` (Cloudflare o `.env`) |
| 2 | ID de medición de GA4 `G-XXXXXXXXXX` | Variable GTM `CONST - GA4 Measurement ID` |
| 3 | ID del píxel de Meta | Variable GTM `CONST - Meta Pixel ID` |
| 4 | ID de conversión de Google Ads `AW-XXXXXXXXX` | Variable GTM `CONST - Google Ads Conversion ID` |
| 5 | Etiqueta de conversión de Google Ads | Variable GTM `CONST - Google Ads Conversion Label` |

## Pasos
1. En GTM crea un contenedor Web. Admin > Importar contenedor > `flova-contenedor-GTM.json` > espacio de trabajo nuevo > **Combinar** (renombrar en conflicto).
2. Edita las 4 variables `CONST - …` (datos 2 a 5). No toques las etiquetas.
3. Vista previa en GTM con tu URL: acepta cookies y envía el formulario de contacto; debe dispararse `generate_lead`.
4. Publica. Pon `PUBLIC_GTM_ID` en Cloudflare y vuelve a desplegar.
5. En GA4 marca `generate_lead` como evento clave. En Meta y Google Ads verifica la conversión con sus herramientas de prueba.

## Eventos que envía el sitio (dataLayer)
- `generate_lead` (`lead_origen`: contacto, newsletter, agenda o recurso): contacto y newsletter al enviarse; agenda y recursos al cargar su página de gracias (una vez por sesión).
- `cta_click` (`cta`: header, hero, cta_final; `destino`).
- `contact_click` (`medio`: telefono, correo, whatsapp).
- `agenda_descalificado`: presupuesto por debajo del mínimo.

## Consentimiento
Por defecto todo está denegado. Las etiquetas del contenedor ya exigen `analytics_storage` (GA4) o `ad_storage` (Meta, Google Ads). El banner (`Consent.astro`) actualiza el permiso con Aceptar o Rechazar y el botón "Preferencias de cookies" del pie lo reabre.

## Antes de dar por bueno
Este contenedor se generó sin poder importarlo en GTM desde aquí. Si el importador marca algún error, avísame con el mensaje exacto y lo ajusto.
