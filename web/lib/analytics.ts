// Google Analytics 4, loaded only after the visitor accepts it in components/Consent.tsx.
// Until then nothing is requested from Google and no cookie is set. Page changes made by
// client navigation are counted by GA4 enhanced measurement (browser history events).
export const GA_ID = "G-0HBZBQ1VY0";

const KEY = "analytics-consent";
export type Choice = "granted" | "denied";

type GtagWindow = Window & { dataLayer?: unknown[] };

// Used when storage is blocked, so the banner can still be dismissed for this page load.
let memory: Choice | null = null;
const listeners = new Set<() => void>();

export function readChoice(): Choice | null {
  try {
    const v = localStorage.getItem(KEY);
    if (v === "granted" || v === "denied") return v;
  } catch {}
  return memory;
}

export function saveChoice(choice: Choice) {
  memory = choice;
  try {
    localStorage.setItem(KEY, choice);
  } catch {}
  listeners.forEach((fn) => fn());
}

export function subscribeChoice(fn: () => void) {
  listeners.add(fn);
  window.addEventListener("storage", fn); // a choice made in another tab
  return () => {
    listeners.delete(fn);
    window.removeEventListener("storage", fn);
  };
}

let loaded = false;

// gtag.js only understands the `arguments` object, not a plain array.
function gtag(...args: unknown[]): void;
function gtag() {
  // eslint-disable-next-line prefer-rest-params
  (window as GtagWindow).dataLayer?.push(arguments);
}

export function loadAnalytics() {
  if (loaded) return;
  loaded = true;
  const w = window as GtagWindow;
  w.dataLayer = w.dataLayer || [];
  gtag("consent", "default", {
    analytics_storage: "granted",
    ad_storage: "denied",
    ad_user_data: "denied",
    ad_personalization: "denied",
  });
  gtag("js", new Date());
  gtag("config", GA_ID, { allow_google_signals: false, allow_ad_personalization_signals: false });
  const s = document.createElement("script");
  s.async = true;
  s.src = `https://www.googletagmanager.com/gtag/js?id=${GA_ID}`;
  document.head.appendChild(s);
}

export function trackContact(href: string) {
  if (!loaded) return;
  if (href.startsWith("mailto:")) gtag("event", "contact_email");
  else if (href.startsWith("tel:")) gtag("event", "contact_phone");
  else if (href.startsWith("https://wa.me/")) gtag("event", "contact_whatsapp");
}

// Consent withdrawn: delete GA's cookies and reload, which is the only way to unload gtag.js.
export function stopAnalytics() {
  if (!loaded) return;
  (window as unknown as Record<string, unknown>)[`ga-disable-${GA_ID}`] = true;
  for (const c of document.cookie.split("; ")) {
    const name = c.split("=")[0];
    if (!/^_ga(_|$)/.test(name)) continue;
    for (const domain of ["", `; domain=${location.hostname}`]) {
      document.cookie = `${name}=; path=/; expires=Thu, 01 Jan 1970 00:00:00 GMT${domain}`;
    }
  }
  location.reload();
}
