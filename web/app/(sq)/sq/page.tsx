import type { Metadata } from "next";
import PageView from "@/components/PageView";
import { getPage, toMetadata } from "@/lib/pages";

export const metadata: Metadata = toMetadata(getPage("/sq/"));

export default function Page() {
  return <PageView page={getPage("/sq/")} />;
}
