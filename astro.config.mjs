import { defineConfig } from "astro/config";
import mdx from "@astrojs/mdx";

export default defineConfig({
  site: "https://prasi.dev",
  integrations: [mdx()],
});
