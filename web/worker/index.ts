// Runs before the static assets so leke.dev keeps the redirects GitHub Pages had:
//   http -> https, any other host (www, workers.dev) -> leke.dev, /path -> /path/, /path/index.html -> /path/
//   (all permanent 301s), and adds security headers to every response it serves.
// Everything else is served from the Next.js static export in ./out.
interface Env {
  ASSETS: { fetch(request: Request): Promise<Response> };
}

const BOT = /bot|crawl|spider|slurp|google|bing|yandex|baidu|duckduck|facebookexternalhit|lighthouse/i;

// The full Content-Security-Policy (with per-page script hashes) is a <meta> tag added to
// every page by scripts/csp.mjs. This header adds what a <meta> CSP can't do (frame-ancestors)
// and applies to every response, including non-HTML ones. Both policies are enforced.
const SECURITY_HEADERS: Record<string, string> = {
  "content-security-policy": "frame-ancestors 'none'; base-uri 'none'; object-src 'none'; form-action 'none'; upgrade-insecure-requests",
  "strict-transport-security": "max-age=63072000; includeSubDomains; preload",
  "x-content-type-options": "nosniff",
  "referrer-policy": "strict-origin-when-cross-origin",
  "x-frame-options": "DENY",
  "cross-origin-opener-policy": "same-origin",
  "cross-origin-resource-policy": "same-site",
  "permissions-policy":
    "accelerometer=(), autoplay=(), browsing-topics=(), camera=(), display-capture=(), encrypted-media=(), fullscreen=(self), geolocation=(), gyroscope=(), hid=(), idle-detection=(), magnetometer=(), microphone=(), midi=(), payment=(), publickey-credentials-get=(), serial=(), usb=(), xr-spatial-tracking=()",
};

function secure(res: Response): Response {
  const out = new Response(res.body, res);
  for (const [k, v] of Object.entries(SECURITY_HEADERS)) out.headers.set(k, v);
  return out;
}

async function handle(request: Request, env: Env): Promise<Response> {
  const url = new URL(request.url);

  // Any other hostname (www, the *.workers.dev URL, anything Cloudflare routes here later)
  // and plain http go to the one canonical origin.
  if (url.hostname !== "leke.dev" || url.protocol !== "https:") {
    url.hostname = "leke.dev";
    url.protocol = "https:";
    return Response.redirect(url.toString(), 301);
  }

  // /index.html and /some/page/index.html -> the clean directory URL.
  if (url.pathname.endsWith("/index.html")) {
    url.pathname = url.pathname.slice(0, -"index.html".length);
    return Response.redirect(url.toString(), 301);
  }

  // Browsers opening /sitemap.xml get a styled, clickable HTML view (Chrome no longer
  // applies the XSL stylesheet). Crawlers don't send Sec-Fetch-Dest, so they keep getting XML.
  if (url.pathname === "/sitemap.xml" && request.headers.get("sec-fetch-dest") === "document" && !BOT.test(request.headers.get("user-agent") ?? "")) {
    const view = await env.ASSETS.fetch(new Request(new URL("/_sitemap/", url).toString()));
    if (view.ok) {
      const headers = new Headers(view.headers);
      headers.set("content-type", "text/html; charset=utf-8");
      headers.set("vary", "Sec-Fetch-Dest, User-Agent");
      headers.set("cache-control", "no-cache");
      headers.set("x-robots-tag", "noindex");
      return new Response(view.body, { status: 200, headers });
    }
  }

  // Page URLs without the trailing slash: redirect permanently if the page exists.
  const last = url.pathname.split("/").pop() ?? "";
  if (url.pathname !== "/" && !url.pathname.endsWith("/") && !last.includes(".")) {
    const withSlash = new URL(url);
    withSlash.pathname += "/";
    const probe = await env.ASSETS.fetch(new Request(withSlash.toString(), { method: "HEAD" }));
    if (probe.ok) return Response.redirect(withSlash.toString(), 301);
  }

  return env.ASSETS.fetch(request);
}

export default {
  async fetch(request: Request, env: Env): Promise<Response> {
    return secure(await handle(request, env));
  },
};
