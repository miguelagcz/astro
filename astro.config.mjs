import { defineConfig } from "astro/config";
import sitemap from "@astrojs/sitemap";

export default defineConfig({
  site: "https://flovamedia.com",
  trailingSlash: "never",
  build: { format: "file" }, // /seo -> seo.html, igual que las URLs limpias actuales
  integrations: [sitemap({ filter: (u) => !/\/(gracias|recursos\/|agenda\/gracias|academia\/manuales\/)/.test(u) })],
});
