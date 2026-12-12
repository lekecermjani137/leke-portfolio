import type { ReactNode } from "react";
import Enhance from "@/components/Enhance";
import { GA_SNIPPET } from "@/lib/analytics";
import { pagePaths } from "@/lib/pages";
import "@/styles/site.css";

export default function RootShell({ lang, children }: { lang: string; children: ReactNode }) {
  return (
    <html lang={lang}>
      <head>
        <script dangerouslySetInnerHTML={{ __html: GA_SNIPPET }} />
      </head>
      <body>
        {children}
        <Enhance paths={pagePaths} />
      </body>
    </html>
  );
}
