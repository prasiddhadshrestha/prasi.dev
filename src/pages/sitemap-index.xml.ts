import { getCollection } from "astro:content";
import type { APIRoute } from "astro";

export const GET: APIRoute = async () => {
  const base = "https://prasi.dev";
  const staticRoutes = ["/", "/projects", "/research", "/notes", "/about", "/now"];
  const notes = await getCollection("notes");
  const noteRoutes = notes.map((n) => `/notes/${n.id}`);
  const urls = [...staticRoutes, ...noteRoutes]
    .map((path) => `  <url><loc>${base}${path}</loc></url>`)
    .join("\n");

  const body = `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
${urls}
</urlset>
`;
  return new Response(body, {
    headers: { "Content-Type": "application/xml; charset=utf-8" },
  });
};
