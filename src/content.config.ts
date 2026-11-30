import { defineCollection, z } from "astro:content";
import { glob } from "astro/loaders";

const blog = defineCollection({
  loader: glob({ pattern: "*.md", base: "./src/content/blog" }),
  schema: ({ image }) => z.object({
    title: z.string(), seoTitle: z.string(), description: z.string(), subtitle: z.string(), eyebrow: z.string(),
    categoria: z.enum(["Facebook Ads", "Google Ads", "SEO", "Diseño web", "CRO", "General"]),
    vertical: z.string().optional(), autor: z.string(),
    fecha: z.coerce.date(), actualizado: z.coerce.date().optional(), lecturaMin: z.number(),
    imagen: image().optional(), pilar: z.boolean().default(false),
    ficha: z.array(z.object({ dato: z.string(), valor: z.string() })).default([]),
    servicio: z.object({ etiqueta: z.string(), html: z.string() }).optional(),
    siguientePaso: z.object({ titulo: z.string(), html: z.string() }).optional(),
    faq: z.array(z.object({ q: z.string(), a: z.string() })).default([]),
    fuentes: z.array(z.string()).default([]),
  }),
});
export const collections = { blog };
