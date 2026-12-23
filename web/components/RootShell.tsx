import type { ReactNode } from "react";
import Consent from "@/components/Consent";
import Enhance from "@/components/Enhance";
import { pagePaths } from "@/lib/pages";
import "@/styles/site.css";

export default function RootShell({ lang, children }: { lang: string; children: ReactNode }) {
  return (
    <html lang={lang}>
      <head />
      <body>
        {children}
        <Enhance paths={pagePaths} />
        <Consent lang={lang} />
      </body>
    </html>
  );
}
