---
title: "Meta CAPI: qué es la API de Conversiones y cómo usarla"
seoTitle: "Meta CAPI: qué es la API de Conversiones y cómo usarla"
description: "Qué es la API de Conversiones de Meta, por qué el Pixel ya no alcanza, cómo se configura sin duplicar eventos y cómo usarla para recibir leads de mejor calidad."
subtitle: "El Pixel ve lo que pasa en el navegador; la API de Conversiones ve lo que pasa en tu negocio. Por qué necesitas las dos y cómo conectarlas."
eyebrow: "Guía · Facebook Ads"
categoria: "Facebook Ads"
autor: "Equipo editorial de Flova Media"
fecha: 2026-10-07
actualizado: 2026-10-07
lecturaMin: 7
imagen: ../../assets/blog/meta-ads-api-de-conversiones-capi.webp
ficha: [{"dato": "De dónde salen los eventos", "valor": "Tu servidor o tu CRM"}, {"dato": "Configuración que recomienda Meta", "valor": "Pixel + API, en paralelo"}, {"dato": "Ventana para eliminar duplicados", "valor": "48 horas"}, {"dato": "Mínimo para optimizar con tu CRM", "valor": "200 leads al mes"}]
servicio: {"etiqueta": "Servicio relacionado · Facebook Ads", "html": "Conectar la API bien es tanto tarea técnica como de proceso comercial. En nuestra <a href=\"/facebook-ads\">implementación de la API de Conversiones y gestión de Meta Ads</a> configuramos el envío desde tu sitio o tu CRM, revisamos que no haya duplicados y definimos contigo qué etapa de tu venta le conviene optimizar a Meta."}
siguientePaso: {"titulo": "Lo que deberías hacer ahora", "html": "Abre el Administrador de Eventos de Meta, elige tu evento de lead y revisa de dónde llega: si solo dice navegador, no tienes la API conectada. Después compara los leads de los últimos 30 días contra los de tu CRM. Si la diferencia es grande, ya sabes cuánto le estás escondiendo al algoritmo. Si quieres seguir aprendiendo, descarga nuestras <a href=\"/recursos/guia-facebook-ads\">guías de Marketing Digital</a>."}
faq: [{"q": "¿La API de Conversiones reemplaza al Pixel de Meta?", "a": "<p>No. Meta recomienda usar los dos al mismo tiempo, en lo que llama una configuración redundante: el Pixel manda los eventos desde el navegador del visitante y la API los manda desde tu servidor. Si uno de los dos pierde un evento, el otro lo cubre.</p>\n<p>El Pixel sigue siendo útil para lo que pasa dentro de tu sitio en tiempo real, y la API es la única forma de mandar lo que pasa después y fuera del sitio: la cita que se agendó por teléfono, el apartado que se firmó en la oficina de ventas. Juntos le dan a Meta una imagen mucho más completa que cualquiera de los dos por separado.</p>"}, {"q": "¿Necesito un programador para instalar la API de Conversiones?", "a": "<p>Depende de tu plataforma. Si tu sitio está en una plataforma con integración oficial de Meta, como varias tiendas en línea y gestores de contenido populares, la conexión se activa en unos cuantos pasos sin escribir código. Meta también ofrece una puerta de enlace que se instala en tu propia nube con un asistente.</p>\n<p>Si tu sitio está programado a mano o quieres mandar eventos desde tu CRM, sí necesitas a alguien técnico, porque los eventos se envían desde tu servidor con la información del cliente cifrada. No es un proyecto enorme, pero conviene hacerlo bien desde el principio: un evento mal configurado puede contar doble o mandar datos incompletos.</p>"}, {"q": "¿Qué es la calidad de coincidencia de eventos?", "a": "<p>Es una calificación del 1 al 10 que Meta te muestra en el Administrador de Eventos para tus eventos web. Mide qué tan bien puede relacionar cada evento que le mandas con una persona real en Facebook o Instagram, según la información del cliente que incluyas: correo, teléfono, nombre y los identificadores del navegador.</p>\n<p>Entre más alta, mejor puede Meta atribuir tus resultados y encontrar a personas parecidas a tus clientes. Para subirla, manda todos los datos que tengas de cada contacto, cifrados como pide Meta, y no solo uno. Un formulario que ya pide correo y teléfono te da casi todo lo necesario.</p>"}, {"q": "¿Cómo evito que se dupliquen los eventos entre el Pixel y la API?", "a": "<p>Mandando el mismo identificador de evento y el mismo nombre de evento desde los dos lados. Cuando Meta recibe dos eventos con el mismo nombre y el mismo identificador dentro de 48 horas, se queda con uno y descarta el otro.</p>\n<p>Si no lo haces, cada lead se cuenta dos veces: tus reportes se ven el doble de buenos y el algoritmo aprende con datos inflados. Antes de dar por terminada la instalación, usa la herramienta de prueba de eventos de Meta y confirma que los eventos aparecen como deduplicados.</p>"}, {"q": "¿Sirve la API de Conversiones si uso formularios de Meta para captar leads?", "a": "<p>Sí, y es de los usos más valiosos para un negocio de alto ticket. Meta tiene una forma de conectar tu CRM para mandarle de regreso qué leads de sus formularios avanzaron en tu proceso de venta, y así optimizar tus campañas hacia leads de calidad en lugar de solo más formularios llenos.</p>\n<p>Tiene requisitos: según su documentación, necesitas al menos unos 200 leads al mes, subir los datos al menos una vez al día, guardar el identificador de cada lead en tu CRM y que la etapa que eliges para optimizar ocurra dentro de los 28 días siguientes al lead. Si no llegas a ese volumen, todavía te conviene mandar tus ventas como eventos fuera de línea para medir mejor.</p>"}]
fuentes: ["<a href=\"https://developers.facebook.com/docs/marketing-api/conversions-api\" rel=\"noopener noreferrer\" target=\"_blank\">Meta for Developers: qué es la API de Conversiones y qué datos recibe</a>", "<a href=\"https://developers.facebook.com/docs/marketing-api/conversions-api/deduplicate-pixel-and-server-events\" rel=\"noopener noreferrer\" target=\"_blank\">Meta for Developers: configuración redundante y deduplicación de eventos</a>", "<a href=\"https://developers.facebook.com/docs/marketing-api/conversions-api/best-practices\" rel=\"noopener noreferrer\" target=\"_blank\">Meta for Developers: buenas prácticas, datos del cliente y calidad de coincidencia</a>", "<a href=\"https://developers.facebook.com/docs/marketing-api/conversions-api/conversion-leads-integration\" rel=\"noopener noreferrer\" target=\"_blank\">Meta for Developers: integración del CRM para optimizar por calidad de lead</a>"]
---

El Administrador de Anuncios dice que este mes tuviste 40 leads. Tu CRM dice 55. Y tu equipo de ventas dice que de esos 55, los que de verdad agendaron cita vinieron de campañas que Meta reporta como las peores. Tres versiones de la misma realidad, y el algoritmo está optimizando con la más incompleta.

Eso pasa porque el Pixel solo ve una parte de lo que ocurre. La **API de Conversiones**, o CAPI, existe para llenar los huecos. Este artículo forma parte de nuestro clúster sobre [Facebook Ads y Meta Ads](/blog/que-es-facebook-ads-como-funciona), y aquí vemos qué es, cómo se configura sin romper tus reportes y cómo usarla para que Meta te traiga clientes, no solo formularios.

## Qué es la API de Conversiones

Es una conexión directa entre tu servidor, tu plataforma web o tu CRM y Meta. Por ahí le mandas los eventos importantes de tu negocio, como un lead, una cita agendada o una venta, para que Meta los use para medir resultados, mejorar la segmentación y bajar tu costo por resultado.

La diferencia con el Pixel está en de dónde sale el dato. El Pixel es un código que corre en el navegador de quien visita tu sitio. La API manda el dato desde tu servidor. Piénsalo así: el Pixel es el encargado que cuenta a la gente que entra por la puerta; la API de Conversiones es tu libro de ventas. Los dos sirven, pero solo uno sabe quién terminó comprando.

Antes de conectarla conviene tener la cuenta ordenada, con los eventos y la estructura que describimos en [cómo estructurar una cuenta de Meta Ads](/blog/como-estructurar-cuenta-meta-ads).

## Por qué el Pixel ya no alcanza

Durante años el Pixel fue suficiente. Hoy pierde eventos por varias razones que no controlas: navegadores que bloquean cookies y rastreadores, bloqueadores de anuncios, la función de privacidad de Apple que desde iOS 14 permite a los usuarios negarse al seguimiento entre aplicaciones, y conexiones lentas en las que el código no alcanza a cargar antes de que la persona se vaya.

Cada evento que se pierde es información que el algoritmo no recibe. Y el algoritmo de Meta aprende de lo que le mandas: si le llega solo una parte de tus leads, aprende con una muestra incompleta y te busca más personas parecidas a esa muestra, no a tus clientes reales.

Hay un segundo problema, más grande para un negocio de alto ticket: el Pixel solo ve lo que pasa en tu sitio. La venta de un departamento o de un sistema solar no ocurre en un formulario; ocurre semanas después, en una junta, en una visita, en un contrato. Eso el Pixel nunca lo va a ver.

## Cómo funciona junto con el Pixel

Meta recomienda una **configuración redundante**: mandar los mismos eventos por el Pixel y por la API al mismo tiempo. Si el navegador bloquea el Pixel, el servidor lo cubre. Si el servidor tarda, el Pixel ya avisó.

Para que eso no cuente doble, cada evento lleva un identificador. Cuando Meta recibe el mismo evento con el mismo nombre y el mismo identificador por las dos vías dentro de 48 horas, se queda con uno y descarta el otro. A eso se le llama **deduplicación**, y es el paso que más se hace mal.

El otro ingrediente es la información del cliente. Junto con cada evento mandas los datos que tengas del contacto, como correo, teléfono, nombre y los identificadores del navegador, cifrados antes de enviarlos. Con eso Meta relaciona el evento con una persona real. Qué tan bien lo logra se mide con la **calidad de coincidencia de eventos**, una calificación del 1 al 10 que ves en el Administrador de Eventos.

## Formas de implementarla

- **Integración de una plataforma.** Varias plataformas de tienda en línea y gestores de contenido tienen conexión oficial con Meta. Se activa desde su panel, sin escribir código. Es la vía más rápida si tu sitio vive en una de ellas.
- **Puerta de enlace de Meta.** Meta ofrece una opción que se instala con un asistente en tu propia nube y manda los eventos del Pixel también por servidor. Es un punto medio: no requiere programar, pero sí administrar ese servicio.
- **Integración directa.** Tu servidor manda los eventos a Meta con su propio código. Es la opción más flexible y la que necesitas si tu sitio está programado a mano o si quieres mandar eventos desde tu CRM.

En un sitio programado a mano, la forma más limpia es que el mismo código que guarda el formulario de contacto mande el evento de lead a Meta en ese momento, con el mismo identificador que dispara el Pixel en la página de gracias. Así la deduplicación queda resuelta desde el diseño.

## Del formulario a la venta: la API y tu CRM

Aquí está el verdadero valor para un negocio de alto ticket. La API también recibe eventos que ocurren fuera de tu sitio: la cita confirmada, la visita a la oficina de ventas, el apartado, la venta. Mandarlos le enseña a Meta cuáles de tus leads se convierten en clientes.

Si usas los formularios instantáneos de Meta, existe una integración pensada para esto: conectas tu CRM, eliges la etapa de tu proceso que más te importa, por ejemplo "cita agendada", y Meta optimiza tus campañas para conseguir leads que lleguen a esa etapa, no solo formularios llenos. Su documentación pide al menos unos 200 leads al mes, subir los datos diario, guardar el identificador de cada lead y que la etapa elegida ocurra dentro de los 28 días siguientes.

Si todavía no llegas a ese volumen, igual conviene mandar tus ventas como eventos fuera de línea: te permiten medir qué campañas traen clientes de verdad y armar públicos con tus mejores compradores, la base de los [públicos similares](/blog/publicos-personalizados-y-lookalike) que mejor funcionan.

## Errores comunes

Ordenados por lo que más cuestan:

1. **No deduplicar.** Cada lead se cuenta dos veces, tus reportes mienten a tu favor y el algoritmo aprende con datos inflados.
2. **Mandar eventos sin datos del cliente.** Un evento sin correo ni teléfono casi no se puede relacionar con nadie. Meta incluso rechaza eventos que solo traen datos demasiado genéricos.
3. **Marcar como lead lo que no es un lead.** Una visita a la página de contacto no es un prospecto. Si se lo reportas a Meta como tal, te va a traer más curiosos.
4. **Mandar datos sensibles.** Detalles de salud, finanzas personales o información que tu aviso de privacidad no contempla no deben viajar en los eventos. Revisa tu aviso de privacidad con tu abogado antes de conectar el CRM.
5. **Instalarla y no revisarla.** Un cambio en el formulario o en el servidor puede romper el envío sin que nadie se entere. Revisa el Administrador de Eventos cada semana.

## Cómo se ve esto en tu industria

### Desarrolladoras inmobiliarias

Las etapas que vale la pena mandar son cita agendada, visita al desarrollo o al departamento muestra, apartado y firma. Optimizar hacia la visita, en lugar del formulario, suele cambiar por completo el tipo de lead que llega. La estrategia de campañas está en [Facebook Ads para inmobiliarias](/blog/facebook-ads-para-inmobiliarias).

### Empresas de energía solar

Visita técnica, cotización entregada e instalación firmada. Como el ciclo puede ser largo, la visita técnica suele ser la mejor etapa para optimizar: ocurre dentro de la ventana y ya filtra a los curiosos. Lo complementa [Facebook Ads para energía solar](/blog/facebook-ads-para-energia-solar).

### Clínicas y consultorios

Aquí la regla es la prudencia: manda que hubo una cita, nunca el motivo de consulta ni el tratamiento. Meta restringe el uso de información de salud, y tus pacientes también esperan que no viaje a ningún lado. El evento "cita agendada" sin más detalle basta para optimizar.

### Despachos y servicios B2B

Ciclos largos y pocas ventas. Normalmente no llegas al volumen para optimizar con el CRM, pero sí te conviene mandar las propuestas aceptadas como eventos fuera de línea para saber qué campañas generan negocio y construir públicos con tus mejores clientes.

## Cómo medirlo y qué esperar

En el Administrador de Eventos revisa tres cosas: que cada evento llegue por navegador y por servidor, que aparezca como deduplicado y la calificación de calidad de coincidencia. Después compara los leads que reporta Meta contra los de tu CRM: la diferencia entre los dos debería achicarse.

El efecto en campañas no es inmediato. Meta necesita unas semanas con datos más completos para ajustar a quién le muestra tus anuncios, y su propia documentación estima alrededor de un mes para ver el valor de la optimización con el CRM. La métrica que importa al final no es el costo por lead, sino el costo por cita o por venta. Para leer esas cifras sin perderte, revisa [cómo leer el Ads Manager](/blog/como-leer-ads-manager).

Servicio relacionado (enlace interno a la página de servicio)
FAQ
Tarjeta "Lo que deberías hacer ahora"
