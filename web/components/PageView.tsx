import { preload } from "react-dom";
import type { SitePage } from "@/lib/pages";

type PreloadAs = NonNullable<Parameters<typeof preload>[1]>["as"];

// Renders one imported page: its preloads, JSON-LD and body markup.
export default function PageView({ page }: { page: SitePage }) {
  for (const p of page.preloads) {
    preload(p.href, {
      as: p.as as PreloadAs,
      type: p.type,
      fetchPriority: p.fetchpriority as "high" | undefined,
      crossOrigin: p.crossorigin ? "anonymous" : undefined,
    });
  }
  return (
    <>
      {page.jsonld.map((j, i) => (
        <script key={i} type="application/ld+json" dangerouslySetInnerHTML={{ __html: j }} />
      ))}
      <div style={{ display: "contents" }} dangerouslySetInnerHTML={{ __html: page.body }} />
    </>
  );
}
