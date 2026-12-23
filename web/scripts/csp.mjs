// Post-build: add a strict Content-Security-Policy <meta> to every exported HTML page.
//
// Run after `next build` (see package.json "build"). Each page gets the SHA-256 hashes of
// its own inline scripts (Next's RSC payload), so no 'unsafe-inline' is
// needed for scripts. Any script injected later (XSS, a tampered build, a rogue edit to
// pages.json) won't match a hash and the browser refuses to run it.
//
// Directives that a <meta> CSP can't carry (frame-ancestors, report-to) are sent as an
// HTTP header by worker/index.ts. Both policies are enforced together.
//
// Run from web/:  node scripts/csp.mjs
import { createHash } from "node:crypto";
import { readdirSync, readFileSync, statSync, writeFileSync } from "node:fs";
import { join } from "node:path";

const OUT = join(import.meta.dirname, "..", "out");

// Third parties the pages legitimately load. Keep this list short and explicit.
// Google Analytics only loads after the visitor accepts it (components/Consent.tsx). Its script
// source is limited to the gtag.js path, so other scripts on that host (GTM containers) stay blocked.
const GA_SCRIPT = ["https://www.googletagmanager.com/gtag/js"];
const GA_BEACON = ["https://*.google-analytics.com", "https://*.analytics.google.com", "https://www.googletagmanager.com"];
const CF_INSIGHTS_SCRIPT = ["https://static.cloudflareinsights.com"]; // auto-injected by Cloudflare Web Analytics
const CF_INSIGHTS_BEACON = ["https://cloudflareinsights.com"];

function policy(hashes) {
  return [
    "default-src 'self'",
    `script-src 'self' ${hashes.map((h) => `'sha256-${h}'`).join(" ")} ${[...CF_INSIGHTS_SCRIPT, ...GA_SCRIPT].join(" ")}`,
    // Inline <style> comes from Next's experimental inlineCss; styles can't run code.
    "style-src 'self' 'unsafe-inline'",
    "img-src 'self' data: https://*.google-analytics.com https://www.googletagmanager.com",
    "font-src 'self'",
    `connect-src 'self' ${[...CF_INSIGHTS_BEACON, ...GA_BEACON].join(" ")}`,
    "manifest-src 'self'",
    "media-src 'self'",
    "frame-src 'none'",
    "worker-src 'none'",
    "object-src 'none'",
    "base-uri 'none'",
    "form-action 'none'",
    "upgrade-insecure-requests",
  ].join("; ");
}

// Executable inline scripts only: no src, and not a data block such as application/ld+json.
const SCRIPT = /<script\b([^>]*)>([\s\S]*?)<\/script>/gi;
function inlineScriptHashes(html) {
  const out = new Set();
  for (const [, attrs, body] of html.matchAll(SCRIPT)) {
    if (/\bsrc\s*=/i.test(attrs)) continue;
    const type = attrs.match(/\btype\s*=\s*["']?([^"'\s>]+)/i)?.[1]?.toLowerCase();
    if (type && !["text/javascript", "module", "application/javascript"].includes(type)) continue;
    out.add(createHash("sha256").update(body, "utf8").digest("base64"));
  }
  return [...out];
}

function* htmlFiles(dir) {
  for (const name of readdirSync(dir)) {
    const p = join(dir, name);
    if (statSync(p).isDirectory()) yield* htmlFiles(p);
    else if (name.endsWith(".html")) yield p;
  }
}

const MARK = '<meta http-equiv="Content-Security-Policy"';
let count = 0;
for (const file of htmlFiles(OUT)) {
  let html = readFileSync(file, "utf8");
  if (html.includes(MARK)) throw new Error(`${file} already has a CSP meta; run on a fresh build`);
  const meta = `${MARK} content="${policy(inlineScriptHashes(html))}"/>`;
  // As early as possible in <head> (right after the charset), so it covers every script.
  const charset = html.match(/<meta charSet="utf-8"\/>|<meta charset="utf-8"\s*\/?>/i);
  if (charset) html = html.replace(charset[0], charset[0] + meta);
  else if (/<head>/i.test(html)) html = html.replace(/<head>/i, "<head>" + meta);
  else throw new Error(`${file}: no <head> to put the CSP in`);
  writeFileSync(file, html);
  count++;
}
if (!count) throw new Error(`No HTML files under ${OUT}; run next build first`);
console.log(`CSP added to ${count} HTML files`);
