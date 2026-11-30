export const servicios = [
  { slug: "facebook-ads", nombre: "Facebook Ads", categoria: "Facebook Ads", corto: "Campañas en Meta que llenan tu agenda de prospectos calificados." },
  { slug: "google-ads", nombre: "Google Ads", categoria: "Google Ads", corto: "Aparece cuando tu cliente ya está buscando lo que vendes." },
  { slug: "seo", nombre: "SEO", categoria: "SEO", corto: "Posicionamiento orgánico enfocado en búsquedas con intención de compra." },
  { slug: "diseno-web", nombre: "Diseño web", categoria: "Diseño web", corto: "Páginas de aterrizaje y sitios diseñados para convertir visitas en clientes." },
  { slug: "cro", nombre: "CRO", categoria: "CRO", corto: "Optimización de conversión: más clientes con el mismo tráfico." },
] as const;
export type Servicio = (typeof servicios)[number];
