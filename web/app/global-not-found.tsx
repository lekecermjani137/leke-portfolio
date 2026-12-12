import type { Metadata } from "next";
import { GA_SNIPPET } from "@/lib/analytics";

export const metadata: Metadata = {
  title: { absolute: "Page not found | Leke Cermjani" },
  robots: "noindex",
  icons: { icon: [{ url: "/favicon.ico", sizes: "any" }, { url: "/favicon.svg", type: "image/svg+xml" }] },
};

const css = `
body{margin:0;min-height:100vh;display:grid;place-items:center;background:#111;color:#F8F5EF;font-family:Roboto,system-ui,-apple-system,"Segoe UI",Arial,sans-serif;text-align:center;padding:24px}
h1{font-family:"Playfair Display",Georgia,serif;font-weight:500;font-size:clamp(40px,7vw,72px);margin:0 0 12px}
p{color:rgba(248,245,239,.7);margin:0 0 32px}
a{display:inline-block;padding:14px 28px;border:1px solid #C9A84C;color:#C9A84C;text-decoration:none;border-radius:999px}
a:hover{background:#C9A84C;color:#111}`;

export default function GlobalNotFound() {
  return (
    <html lang="en">
      <head>
        <script dangerouslySetInnerHTML={{ __html: GA_SNIPPET }} />
        <style dangerouslySetInnerHTML={{ __html: css }} />
      </head>
      <body>
        <main>
          <h1>Page not found</h1>
          <p>This page doesn’t exist. You can find my work, services and contact details on the homepage.</p>
          <a href="/">Back to leke.dev</a>
        </main>
      </body>
    </html>
  );
}
