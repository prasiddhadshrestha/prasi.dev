import { getCollection } from "astro:content";
import type { APIRoute } from "astro";

function escapeXml(str: string): string {
  return str
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&apos;");
}

export const GET: APIRoute = async ({ site }) => {
  const base = (site?.toString() || "https://prasi.dev").replace(/\/$/, "");
  const notes = (await getCollection("notes")).sort((a, b) =>
    b.data.date.localeCompare(a.data.date)
  );

  const items = notes
    .map(
      (n) => `    <item>
      <title>${escapeXml(n.data.title)}</title>
      <link>${base}/notes/${n.id}</link>
      <guid>${base}/notes/${n.id}</guid>
      <pubDate>${new Date(n.data.date).toUTCString()}</pubDate>
      <description>${escapeXml(n.data.summary)}</description>
    </item>`
    )
    .join("\n");

  const xml = `<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0">
  <channel>
    <title>Prasiddha Das Shrestha | Field Notes</title>
    <link>${base}/notes</link>
    <description>Plain-English engineering investigations on AI reliability, evals, and tail risk.</description>
${items}
  </channel>
</rss>
`;

  return new Response(xml, {
    headers: { "Content-Type": "application/xml; charset=utf-8" },
  });
};
