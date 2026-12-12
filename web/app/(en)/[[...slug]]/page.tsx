import type { Metadata } from "next";
import PageView from "@/components/PageView";
import { getPage, pages, toMetadata } from "@/lib/pages";

type Props = { params: Promise<{ slug?: string[] }> };

export const dynamicParams = false;

export function generateStaticParams() {
  return pages.filter((p) => p.lang === "en").map((p) => ({ slug: p.path.split("/").filter(Boolean) }));
}

const pathOf = (slug?: string[]) => (slug?.length ? `/${slug.join("/")}/` : "/");

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  return toMetadata(getPage(pathOf((await params).slug)));
}

export default async function Page({ params }: Props) {
  return <PageView page={getPage(pathOf((await params).slug))} />;
}
