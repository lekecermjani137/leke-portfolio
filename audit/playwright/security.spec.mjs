// Security regression checks for leke.dev. Re-runnable locally or in CI.
//
//   cd web && npm run preview            # serves the built site on https://localhost:8787
//   (or: npx wrangler dev --port 8787 --local --local-protocol https)
//   cd ../audit && npx -y -p @playwright/test playwright test
//
// BASE_URL defaults to the local Worker. Against production, only these read-only checks run;
// none of them change state.
import { test, expect } from "@playwright/test";
import { readFileSync } from "node:fs";

const BASE = process.env.BASE_URL ?? "https://localhost:8787";
const PAGES = JSON.parse(readFileSync(new URL("../../web/content/pages.json", import.meta.url))).map((p) => p.path);

// Record CSP violations and uncaught errors from the very first script on each page.
test.beforeEach(async ({ page }) => {
  await page.addInitScript(() => {
    window.__cspViolations = [];
    document.addEventListener("securitypolicyviolation", (e) =>
      window.__cspViolations.push(`${e.violatedDirective} ${e.blockedURI}`),
    );
  });
});

for (const path of PAGES) {
  test(`page ${path}: CSP present, nothing blocked, no errors`, async ({ page }) => {
    const errors = [];
    page.on("pageerror", (e) => errors.push(String(e)));
    const res = await page.goto(BASE + path, { waitUntil: "networkidle" });
    expect(res.status()).toBe(200);
    const meta = await page.locator('meta[http-equiv="Content-Security-Policy"]').getAttribute("content");
    expect(meta).toContain("script-src 'self' 'sha256-");
    expect(meta).not.toMatch(/script-src[^;]*'unsafe-(inline|eval)'/);
    // Interact so any deferred (lazy-loaded) script runs too.
    await page.mouse.wheel(0, 600);
    await page.waitForTimeout(600);
    expect(await page.evaluate(() => window.__cspViolations)).toEqual([]);
    expect(errors).toEqual([]);
  });
}

test("CSP blocks an injected inline script (XSS canary)", async ({ page }) => {
  await page.goto(BASE + "/", { waitUntil: "networkidle" });
  const ran = await page.evaluate(async () => {
    const s = document.createElement("script");
    s.textContent = "window.__xssCanary = 1";
    document.body.appendChild(s);
    const img = document.createElement("img");
    img.setAttribute("src", "x");
    img.setAttribute("onerror", "window.__xssCanary2 = 1");
    document.body.appendChild(img);
    await new Promise((r) => setTimeout(r, 300));
    return { inline: window.__xssCanary ?? null, handler: window.__xssCanary2 ?? null };
  });
  expect(ran).toEqual({ inline: null, handler: null });
});

test("client-side navigation keeps working under the CSP", async ({ page }) => {
  await page.goto(BASE + "/", { waitUntil: "networkidle" });
  await page.locator('a[href="/blog/"]').first().click();
  await expect(page).toHaveURL(/\/blog\/$/);
  await expect(page.locator("h1")).not.toHaveText(/couldn.t load/i);
  expect(await page.evaluate(() => window.__cspViolations)).toEqual([]);
});

test("malformed #hash in a link does not crash the page", async ({ page }) => {
  const errors = [];
  page.on("pageerror", (e) => errors.push(String(e)));
  await page.goto(BASE + "/blog/#%E0%A4%A", { waitUntil: "networkidle" });
  await expect(page.locator("h1")).not.toHaveText(/couldn.t load/i);
  expect(errors).toEqual([]);
});

test("security headers on HTML, assets, redirects and 404s", async ({ request }) => {
  for (const [path, status] of [["/", 200], ["/favicon.svg", 200], ["/does-not-exist/", 404], ["/blog", 301]]) {
    const res = await request.get(BASE + path, { maxRedirects: 0 });
    expect(res.status(), path).toBe(status);
    const h = res.headers();
    expect(h["content-security-policy"], path).toContain("frame-ancestors 'none'");
    expect(h["strict-transport-security"], path).toContain("max-age=63072000");
    expect(h["x-content-type-options"], path).toBe("nosniff");
    expect(h["x-frame-options"], path).toBe("DENY");
    expect(h["cross-origin-opener-policy"], path).toBe("same-origin");
    expect(h["referrer-policy"], path).toBe("strict-origin-when-cross-origin");
    expect(h["permissions-policy"], path).toContain("camera=()");
  }
});

test("redirects stay on the site's own origin", async ({ request }) => {
  for (const path of ["/blog", "/blog/index.html", "//evil.example/index.html", "//evil.example/blog", "/%2F%2Fevil.example/index.html"]) {
    const res = await request.get(BASE + path, { maxRedirects: 0 });
    const loc = res.headers()["location"];
    if (!loc) continue;
    expect(new URL(loc, BASE).origin, `${path} -> ${loc}`).toBe(new URL(BASE).origin);
  }
});

test("source, config and tooling files are not served", async ({ request }) => {
  for (const path of ["/.git/config", "/.env", "/package.json", "/web/package.json", "/worker/index.ts", "/content/pages.json", "/_build/build.py", "/.claude/launch.json", "/wrangler.jsonc"]) {
    const res = await request.get(BASE + path, { maxRedirects: 0 });
    expect([301, 404], path).toContain(res.status());
    if (res.status() === 301) expect((await request.get(BASE + path)).status(), path).toBe(404);
  }
});

test("no source maps in the deployed bundle", async ({ page, request }) => {
  await page.goto(BASE + "/", { waitUntil: "networkidle" });
  const scripts = await page.evaluate(() => [...document.scripts].map((s) => s.src).filter((s) => s.startsWith(location.origin)));
  for (const src of scripts) {
    expect((await request.get(src + ".map")).status(), src).toBe(404);
    expect(await (await request.get(src)).text(), src).not.toContain("sourceMappingURL");
  }
});

// Google Analytics must stay off until the visitor accepts. Google's hosts are stubbed here,
// so the tests never send hits to the real GA property.
const GOOGLE = /googletagmanager\.com|google-analytics\.com|analytics\.google\.com/;
async function stubGoogle(context) {
  const hits = [];
  await context.route(GOOGLE, (route) => {
    hits.push(route.request().url());
    return route.fulfill({ status: 200, contentType: "text/javascript", body: 'document.cookie = "_ga=test; path=/"; window.__gaLoaded = 1;' });
  });
  return hits;
}

test("no tracking cookies and no Google requests before consent, even after interaction", async ({ page, context }) => {
  const thirdParty = [];
  page.on("request", (r) => {
    const host = new URL(r.url()).host;
    if (host !== new URL(BASE).host && host !== "static.cloudflareinsights.com" && host !== "cloudflareinsights.com") thirdParty.push(host);
  });
  await stubGoogle(context);
  await page.goto(BASE + "/", { waitUntil: "networkidle" });
  await expect(page.locator(".consent")).toBeVisible();
  await page.mouse.wheel(0, 800);
  await page.waitForTimeout(4500);
  expect(await context.cookies()).toEqual([]);
  expect([...new Set(thirdParty)]).toEqual([]);
});

test("declining keeps analytics off and is remembered", async ({ page, context }) => {
  const hits = await stubGoogle(context);
  await page.goto(BASE + "/sq/", { waitUntil: "networkidle" });
  await page.getByRole("button", { name: "Refuzo" }).click();
  await expect(page.locator(".consent")).toHaveCount(0);
  await page.goto(BASE + "/blog/", { waitUntil: "networkidle" });
  await expect(page.locator(".consent")).toHaveCount(0);
  expect(hits).toEqual([]);
  expect(await context.cookies()).toEqual([]);
});

test("accepting loads gtag.js under the CSP; withdrawing removes it and its cookies", async ({ page, context }) => {
  const hits = await stubGoogle(context);
  await page.goto(BASE + "/", { waitUntil: "networkidle" });
  await page.getByRole("button", { name: "Accept" }).click();
  await page.waitForFunction(() => window.__gaLoaded === 1);
  await expect(page.locator(".consent")).toHaveCount(0);
  expect(await page.evaluate(() => window.__cspViolations)).toEqual([]);

  await page.reload({ waitUntil: "networkidle" });
  await page.waitForFunction(() => window.__gaLoaded === 1);
  expect(hits.length).toBe(2);

  await page.getByRole("button", { name: "Cookie settings" }).click();
  await Promise.all([page.waitForEvent("load"), page.getByRole("button", { name: "Decline" }).click()]);
  await page.waitForLoadState("networkidle");
  expect(await page.evaluate(() => window.__gaLoaded ?? null)).toBeNull();
  expect(await context.cookies()).toEqual([]);
  expect(hits.length).toBe(2);
});

test("CSP blocks other scripts from Google's tag host", async ({ page, context }) => {
  await stubGoogle(context);
  await page.goto(BASE + "/", { waitUntil: "networkidle" });
  await page.evaluate(() => {
    const s = document.createElement("script");
    s.src = "https://www.googletagmanager.com/gtm.js?id=GTM-TEST";
    document.head.appendChild(s);
  });
  await page.waitForTimeout(500);
  expect(await page.evaluate(() => window.__gaLoaded ?? null)).toBeNull();
});

// The project form has no server: it only opens WhatsApp or the email app with the text filled in.
test("project form opens WhatsApp with the message and sends nothing itself", async ({ page, context }) => {
  await context.route("https://wa.me/**", (r) => r.fulfill({ status: 200, contentType: "text/html", body: "ok" }));
  for (const path of ["/", "/sq/", "/sq/dyqan-online/"]) {
    await page.goto(BASE + path, { waitUntil: "networkidle" });
    const posts = [];
    page.on("request", (r) => r.method() === "POST" && new URL(r.url()).pathname !== "/cdn-cgi/rum" && posts.push(r.url()));
    await page.locator('.brief [name="name"]').fill("Test & Co");
    await page.locator('.brief [name="message"]').fill("Përshëndetje ë ç");
    const [popup] = await Promise.all([context.waitForEvent("page"), page.locator('.brief button[value="whatsapp"]').click()]);
    const url = new URL(popup.url() === "about:blank" ? await popup.waitForURL(/wa\.me/).then(() => popup.url()) : popup.url());
    expect(url.origin + url.pathname).toBe("https://wa.me/38345665669");
    expect(url.searchParams.get("text")).toContain("Test & Co");
    expect(url.searchParams.get("text")).toContain("Përshëndetje ë ç");
    expect(posts).toEqual([]);
    expect(await page.evaluate(() => window.__cspViolations)).toEqual([]);
    await popup.close();
  }
});
