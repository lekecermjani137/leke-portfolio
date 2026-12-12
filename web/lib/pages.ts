import type { Metadata } from "next";
import pagesJson from "@/content/pages.json";
import notFoundJson from "@/content/not-found.json";

export type Preload = { href: string; as: string; type?: string; fetchpriority?: string; crossorigin?: boolean };
export type SitePage = {
  path: string;
  lang: string;
  title: string;
  meta: Record<string, string>;
  og: Record<string, string | string[]>;
  twitter: Record<string, string>;
  other: Record<string, string>;
  canonical: string | null;
  hreflang: [string, string][];
  preloads: Preload[];
  icons: { rel: string; href: string; sizes?: string; type?: string }[];
  manifest: string | null;
  jsonld: string[];
  body: string;
};

export const pages = pagesJson as unknown as SitePage[];
export const notFoundPage = notFoundJson as unknown as SitePage;
export const pagePaths = pages.map((p) => p.path);

export function getPage(path: string): SitePage {
  const page = pages.find((p) => p.path === path);
  if (!page) throw new Error(`No page for ${path}`);
  return page;
}

const str = (v: string | string[] | undefined) => (Array.isArray(v) ? v[0] : v);
const list = (v: string | string[] | undefined) => (v === undefined ? undefined : Array.isArray(v) ? v : [v]);

export function toMetadata(p: SitePage): Metadata {
  const og = p.og;
  const tw = p.twitter;
  const ogType = str(og["og:type"]);
  const openGraph = {
    type: ogType,
    siteName: str(og["og:site_name"]),
    url: str(og["og:url"]),
    title: str(og["og:title"]),
    description: str(og["og:description"]),
    images: og["og:image"]
      ? [{ url: str(og["og:image"])!, width: Number(str(og["og:image:width"])), height: Number(str(og["og:image:height"])), alt: str(og["og:image:alt"]) }]
      : undefined,
    locale: str(og["og:locale"]),
    alternateLocale: list(og["og:locale:alternate"]),
    ...(ogType === "profile" ? { firstName: str(og["profile:first_name"]), lastName: str(og["profile:last_name"]) } : {}),
  } as Metadata["openGraph"];

  return {
    title: { absolute: p.title },
    description: p.meta.description,
    authors: p.meta.author ? [{ name: p.meta.author }] : undefined,
    robots: p.meta.robots,
    alternates: {
      canonical: p.canonical ?? undefined,
      languages: p.hreflang.length ? Object.fromEntries(p.hreflang) : undefined,
    },
    icons: {
      icon: p.icons.filter((i) => i.rel === "icon").map((i) => ({ url: i.href, sizes: i.sizes, type: i.type })),
      apple: p.icons.filter((i) => i.rel === "apple-touch-icon").map((i) => ({ url: i.href })),
    },
    manifest: p.manifest ?? undefined,
    openGraph: og["og:title"] ? openGraph : undefined,
    twitter: tw["twitter:card"]
      ? { card: tw["twitter:card"] as "summary_large_image", title: tw["twitter:title"], description: tw["twitter:description"], images: tw["twitter:image"] ? [tw["twitter:image"]] : undefined }
      : undefined,
    other: Object.keys(p.other).length ? p.other : undefined,
  };
}
