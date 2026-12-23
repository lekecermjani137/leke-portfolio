import type { Metadata } from "next";
import PageView from "@/components/PageView";
import { getPage, pages, toMetadata } from "@/lib/pages";

type Props = { params: Promise<{ slug?: string[] }> };

export const dynamicParams = false;

export function generateStaticParams() {
  return pages.filter((p) => p.lang === "sq").map((p) => ({ slug: p.path.split("/").filter(Boolean).slice(1) }));
}

const pathOf = (slug?: string[]) => (slug?.length ? `/sq/${slug.join("/")}/` : "/sq/");

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  return toMetadata(getPage(pathOf((await params).slug)));
}

export default async function Page({ params }: Props) {
  return <PageView page={getPage(pathOf((await params).slug))} />;
}
