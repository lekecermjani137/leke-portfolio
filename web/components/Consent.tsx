"use client";

import { useEffect, useRef, useState, useSyncExternalStore } from "react";
import { loadAnalytics, readChoice, saveChoice, stopAnalytics, subscribeChoice, trackContact, type Choice } from "@/lib/analytics";

const TEXT = {
  en: {
    label: "Cookie choice",
    body: "May I use Google Analytics cookies to see how visitors use this site? They stay off unless you accept.",
    more: "How Google uses this data",
    accept: "Accept",
    decline: "Decline",
    settings: "Cookie settings",
  },
  sq: {
    label: "Zgjedhja për cookies",
    body: "A mund të përdor cookies të Google Analytics për të parë si përdoret kjo faqe? Ato mbeten të fikura nëse nuk pranon.",
    more: "Si i përdor Google këto të dhëna",
    accept: "Prano",
    decline: "Refuzo",
    settings: "Cilësimet e cookies",
  },
};

// Analytics consent: a banner until the visitor chooses, and a "Cookie settings" button
// under the footer to change that choice later.
export default function Consent({ lang }: { lang: string }) {
  const t = lang === "sq" ? TEXT.sq : TEXT.en;
  // "pending" while prerendering/hydrating, so the banner is never in the static HTML.
  const choice = useSyncExternalStore<Choice | null | "pending">(subscribeChoice, readChoice, () => "pending");
  const [reopened, setReopened] = useState(false);
  const settings = useRef<HTMLButtonElement>(null);
  const decline = useRef<HTMLButtonElement>(null);

  useEffect(() => {
    if (choice === "granted") loadAnalytics();
    else if (choice === "denied") stopAnalytics();
  }, [choice]);

  useEffect(() => {
    const onClick = (e: MouseEvent) => {
      const a = (e.target as Element | null)?.closest?.("a[href]");
      if (a) trackContact(a.getAttribute("href") ?? "");
    };
    document.addEventListener("click", onClick);
    return () => document.removeEventListener("click", onClick);
  }, []);

  // Opened from the settings button: move focus to the choice.
  useEffect(() => {
    if (reopened) decline.current?.focus();
  }, [reopened]);

  const choose = (c: Choice) => {
    saveChoice(c);
    if (reopened) settings.current?.focus({ preventScroll: true });
    setReopened(false);
  };

  return (
    <>
      <div className="consent-settings">
        <div className="wrap">
          <button type="button" ref={settings} onClick={() => setReopened(true)}>
            {t.settings}
          </button>
        </div>
      </div>
      {(choice === null || reopened) && (
        <section className="consent" aria-label={t.label}>
          <p>
            {t.body}{" "}
            <a href="https://policies.google.com/technologies/partner-sites" target="_blank" rel="noopener">
              {t.more}
            </a>
          </p>
          <div>
            <button type="button" ref={decline} onClick={() => choose("denied")}>
              {t.decline}
            </button>
            <button type="button" onClick={() => choose("granted")}>
              {t.accept}
            </button>
          </div>
        </section>
      )}
    </>
  );
}
