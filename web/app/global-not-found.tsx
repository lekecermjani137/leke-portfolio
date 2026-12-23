import type { Metadata } from "next";

export const metadata: Metadata = {
  title: { absolute: "Page not found | Leke Cermjani" },
  robots: "noindex",
  icons: { icon: [{ url: "/favicon.ico", sizes: "any" }, { url: "/favicon.svg", type: "image/svg+xml" }] },
};

const css = `
body{margin:0;min-height:100vh;display:grid;place-items:center;background:radial-gradient(90% 80% at 80% 0%,#095531,transparent 60%),#001B08;color:#EDFAF2;font-family:Roboto,system-ui,-apple-system,"Segoe UI",Arial,sans-serif;text-align:center;padding:24px}
h1{font-family:"Playfair Display",Georgia,serif;font-weight:500;font-size:clamp(40px,7vw,72px);margin:0 0 12px}
p{color:rgba(237,250,242,.78);margin:0 0 32px}
a{display:inline-block;padding:14px 28px;background:#EDC06A;border:1px solid #EDC06A;color:#001B08;font-weight:500;text-decoration:none;border-radius:999px}
a:hover{background:#EDFAF2;border-color:#EDFAF2}`;

export default function GlobalNotFound() {
  return (
    <html lang="en">
      <head>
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
