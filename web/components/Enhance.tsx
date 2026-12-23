"use client";

import { useEffect } from "react";
import { usePathname, useRouter } from "next/navigation";
import { trackContact } from "@/lib/analytics";

/**
 * Page behaviour for the imported markup (menu, reveal-on-scroll, split headings,
 * timeline, portrait parallax) plus client-side navigation: clicks on internal
 * links are routed through the Next.js router, so changing page doesn't reload.
 * Re-runs on every route change because the page markup is replaced.
 */
// Set when an internal link click starts a client-side navigation; read (and reset)
// once the new page's markup is in place.
let navigatedByLink = false;

// Element id from a URL #hash. A malformed escape (e.g. a crafted link to /#%E0) makes
// decodeURIComponent throw, which used to crash the page; treat it as "no target".
function hashTarget(hash: string): HTMLElement | null {
  try {
    return document.getElementById(decodeURIComponent(hash.slice(1)));
  } catch {
    return null;
  }
}

export default function Enhance({ paths }: { paths: string[] }) {
  const pathname = usePathname();
  const router = useRouter();

  // Client-side navigation for plain <a> links inside the imported HTML.
  useEffect(() => {
    const known = new Set(paths);
    const sqRoot = (p: string) => p === "/sq/" || p.startsWith("/sq/");

    function internalTarget(a: HTMLAnchorElement): URL | null {
      if (a.target && a.target !== "_self") return null;
      if (a.hasAttribute("download") || a.getAttribute("rel")?.includes("external")) return null;
      const url = new URL(a.href, location.href);
      if (url.origin !== location.origin) return null;
      if (!known.has(url.pathname)) return null; // files such as /sitemap.xml or /llms.txt
      // English and Albanian pages use different root layouts (<html lang>), so let the browser load those.
      if (sqRoot(url.pathname) !== sqRoot(location.pathname)) return null;
      return url;
    }

    function onClick(e: MouseEvent) {
      if (e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
      const a = (e.target as Element | null)?.closest?.("a[href]") as HTMLAnchorElement | null;
      if (!a) return;
      const url = internalTarget(a);
      if (!url) return;
      // Same page with a #hash: let the browser jump to the section.
      if (url.pathname === location.pathname && url.hash) return;
      e.preventDefault();
      // Enhance scrolls once the new page is in place: to the #hash section if there
      // is one, otherwise to the top. (Next's own scroll can't measure the imported
      // markup, which sits in a display:contents wrapper, so it would keep the old position.)
      navigatedByLink = true;
      router.push(url.pathname + url.search + url.hash, { scroll: false });
    }

    const prefetched = new Set<string>();
    function onIntent(e: Event) {
      const a = (e.target as Element | null)?.closest?.("a[href]") as HTMLAnchorElement | null;
      if (!a) return;
      const url = internalTarget(a);
      if (!url || url.pathname === location.pathname || prefetched.has(url.pathname)) return;
      prefetched.add(url.pathname);
      router.prefetch(url.pathname);
    }

    // Project form: there is no server behind it. It opens WhatsApp or the visitor's
    // email app with the message filled in, and nothing is sent or stored by this site.
    function onSubmit(e: SubmitEvent) {
      const form = e.target as HTMLFormElement;
      if (!form.classList.contains("brief")) return;
      e.preventDefault();
      const data = new FormData(form);
      const type = String(data.get("type"));
      const text = `${data.get("name")}\n${type}\n\n${data.get("message")}`;
      const byEmail = (e.submitter as HTMLButtonElement | null)?.value === "email";
      const url = byEmail
        ? `mailto:lekecermjani@gmail.com?subject=${encodeURIComponent(type)}&body=${encodeURIComponent(text)}`
        : `https://wa.me/38345665669?text=${encodeURIComponent(text)}`;
      trackContact(url);
      if (byEmail) location.href = url;
      else window.open(url, "_blank", "noopener");
    }

    document.addEventListener("submit", onSubmit);
    document.addEventListener("click", onClick);
    document.addEventListener("mouseover", onIntent, { passive: true });
    document.addEventListener("touchstart", onIntent, { passive: true });
    return () => {
      document.removeEventListener("submit", onSubmit);
      document.removeEventListener("click", onClick);
      document.removeEventListener("mouseover", onIntent);
      document.removeEventListener("touchstart", onIntent);
    };
  }, [paths, router]);

  // Page behaviour, re-applied to the new markup after each navigation.
  useEffect(() => {
    const cleanups: (() => void)[] = [];
    const on = <K extends keyof WindowEventMap>(t: K, fn: (e: WindowEventMap[K]) => void, opts?: AddEventListenerOptions) => {
      window.addEventListener(t, fn, opts);
      cleanups.push(() => window.removeEventListener(t, fn, opts));
    };
    document.body.style.overflow = "";

    const yr = document.getElementById("yr");
    if (yr) yr.textContent = String(new Date().getFullYear());

    // Nav state and mobile menu
    const nav = document.getElementById("nav");
    const btn = document.getElementById("menuBtn");
    const tl = document.getElementById("timeline");
    const updateRail = () => {
      if (!tl) return;
      const r = tl.getBoundingClientRect();
      const p = (window.innerHeight * 0.6 - r.top) / r.height;
      tl.style.setProperty("--p", Math.max(0, Math.min(1, p)).toFixed(3));
    };
    const reduced = matchMedia("(prefers-reduced-motion: reduce)").matches;
    const finePointer = matchMedia("(pointer:fine)").matches;

    // Scroll progress bar and back-to-top button (UI chrome, not page content)
    const bar = document.createElement("div");
    bar.className = "progress";
    bar.setAttribute("aria-hidden", "true");
    const top = document.createElement("button");
    top.type = "button";
    top.className = "to-top";
    top.setAttribute("aria-label", document.documentElement.lang === "sq" ? "Kthehu lart" : "Back to top");
    top.innerHTML = '<svg viewBox="0 0 54 54" aria-hidden="true"><circle cx="27" cy="27" r="25" pathLength="1"/></svg><span aria-hidden="true">↑</span>';
    const toTop = () => window.scrollTo({ top: 0, behavior: reduced ? "auto" : "smooth" });
    top.addEventListener("click", toTop);
    document.body.append(bar, top);
    cleanups.push(() => {
      bar.remove();
      top.remove();
    });

    let lastY = window.scrollY;
    const onScroll = () => {
      const y = window.scrollY;
      const max = document.documentElement.scrollHeight - window.innerHeight;
      const sp = max > 0 ? Math.min(1, y / max).toFixed(4) : "0";
      document.documentElement.style.setProperty("--sp", sp);
      nav?.classList.toggle("scrolled", y > 20);
      // Hide the bar while scrolling down, bring it back as soon as the visitor scrolls up.
      if (nav && !nav.classList.contains("open")) nav.classList.toggle("hide", y > 400 && y > lastY + 4);
      if (Math.abs(y - lastY) > 4) lastY = y;
      top.classList.toggle("show", y > 700);
      updateRail();
    };
    on("scroll", onScroll, { passive: true });
    on("resize", updateRail);
    onScroll();

    // Highlight where the visitor is: the current page in the menu, and on the
    // homepage the section in view (same for the "On this page" list in posts).
    const menuLinks = Array.from(document.querySelectorAll<HTMLAnchorElement>("#menu a"));
    menuLinks.forEach((a) => {
      const u = new URL(a.href, location.href);
      if (!u.hash && u.pathname !== "/" && location.pathname.startsWith(u.pathname)) {
        a.classList.add("active");
        a.setAttribute("aria-current", "page");
      }
    });
    const spy = (links: HTMLAnchorElement[]) => {
      const targets = links
        .map((a) => {
          const u = new URL(a.href, location.href);
          return u.pathname === location.pathname && u.hash ? ([a, hashTarget(u.hash)] as const) : null;
        })
        .filter((x): x is readonly [HTMLAnchorElement, HTMLElement] => !!x && !!x[1]);
      if (!targets.length) return;
      // Active = the last target whose top has passed 40% of the viewport;
      // none while still above the first one (e.g. in the hero).
      let raf = 0;
      const update = () => {
        raf = 0;
        const line = window.innerHeight * 0.4;
        const atBottom = window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 4;
        let current: HTMLAnchorElement | null = null;
        for (const [a, el] of targets) if (el.getBoundingClientRect().top <= line) current = a;
        if (atBottom) current = targets[targets.length - 1][0];
        targets.forEach(([a]) => a.classList.toggle("active", a === current));
      };
      const schedule = () => {
        if (!raf) raf = requestAnimationFrame(update);
      };
      on("scroll", schedule, { passive: true });
      on("resize", schedule);
      update();
      cleanups.push(() => cancelAnimationFrame(raf));
    };
    spy(menuLinks);
    spy(Array.from(document.querySelectorAll<HTMLAnchorElement>(".toc a")));

    // Cursor spotlight on cards
    if (finePointer && !reduced) {
      const cards = document.querySelectorAll<HTMLElement>(".svc-list li, .cards a, .skill, .faq-list > div, .job, .facts > div, .steps li");
      cards.forEach((c) => {
        c.classList.add("spot");
        const move = (e: PointerEvent) => {
          const r = c.getBoundingClientRect();
          c.style.setProperty("--mx", `${e.clientX - r.left}px`);
          c.style.setProperty("--my", `${e.clientY - r.top}px`);
        };
        c.addEventListener("pointermove", move);
        cleanups.push(() => c.removeEventListener("pointermove", move));
      });

      // Magnetic buttons
      document.querySelectorAll<HTMLElement>(".btn").forEach((b) => {
        const move = (e: PointerEvent) => {
          const r = b.getBoundingClientRect();
          const x = (e.clientX - r.left - r.width / 2) * 0.22;
          const y = (e.clientY - r.top - r.height / 2) * 0.3;
          b.style.transform = `translate(${x.toFixed(1)}px,${y.toFixed(1)}px)`;
        };
        const leave = () => {
          b.style.transform = "";
        };
        b.addEventListener("pointermove", move);
        b.addEventListener("pointerleave", leave);
        cleanups.push(() => {
          b.removeEventListener("pointermove", move);
          b.removeEventListener("pointerleave", leave);
          b.style.transform = "";
        });
      });
    }

    // Count up numbers such as "5+ years" and "200+" when they scroll into view.
    // The real value is in the HTML; it is only animated on screen.
    if (!reduced && "IntersectionObserver" in window) {
      const nums = Array.from(document.querySelectorAll<HTMLElement>(".facts dd")).filter((d) => /^\d+\+/.test(d.textContent ?? ""));
      const io = new IntersectionObserver(
        (entries) => {
          entries.forEach((e) => {
            if (!e.isIntersecting) return;
            io.unobserve(e.target);
            const el = e.target as HTMLElement;
            const text = el.textContent ?? "";
            const m = text.match(/^(\d+)([\s\S]*)$/);
            if (!m) return;
            const end = Number(m[1]);
            const rest = m[2];
            const start = performance.now();
            const dur = 1400;
            const tick = (t: number) => {
              const k = Math.min(1, (t - start) / dur);
              const eased = 1 - Math.pow(1 - k, 3);
              el.textContent = `${Math.round(end * eased)}${rest}`;
              if (k < 1) requestAnimationFrame(tick);
              else el.textContent = text;
            };
            requestAnimationFrame(tick);
          });
        },
        { threshold: 0.6 },
      );
      nums.forEach((n) => io.observe(n));
      cleanups.push(() => io.disconnect());
    }

    if (nav && btn) {
      const closeMenu = () => {
        nav.classList.remove("open");
        document.body.style.overflow = "";
        btn.setAttribute("aria-expanded", "false");
        btn.setAttribute("aria-label", "Open menu");
      };
      const toggle = () => {
        const open = nav.classList.toggle("open");
        document.body.style.overflow = open ? "hidden" : "";
        btn.setAttribute("aria-expanded", String(open));
        btn.setAttribute("aria-label", open ? "Close menu" : "Open menu");
      };
      btn.addEventListener("click", toggle);
      cleanups.push(() => btn.removeEventListener("click", toggle));
      document.querySelectorAll("#menu a").forEach((a) => {
        a.addEventListener("click", closeMenu);
        cleanups.push(() => a.removeEventListener("click", closeMenu));
      });
      on("keydown", (e) => {
        if (e.key === "Escape" && nav.classList.contains("open")) {
          closeMenu();
          btn.focus();
        }
      });
      on("resize", () => {
        if (window.innerWidth > 1080) closeMenu();
      });
      cleanups.push(closeMenu);
    }

    // Split headings into words (homepage)
    document.querySelectorAll<HTMLElement>(".split:not([data-split])").forEach((el) => {
      el.dataset.split = "1";
      let i = 0;
      const walk = (node: Node) => {
        Array.from(node.childNodes).forEach((n) => {
          if (n.nodeType === 3) {
            const frag = document.createDocumentFragment();
            (n.textContent ?? "").split(/(\s+)/).forEach((part) => {
              if (!part) return;
              if (/^\s+$/.test(part)) {
                frag.appendChild(document.createTextNode(" "));
                return;
              }
              const w = document.createElement("span");
              w.className = "w";
              const s = document.createElement("span");
              s.textContent = part;
              s.style.transitionDelay = `${i++ * 0.06}s`;
              w.appendChild(s);
              frag.appendChild(w);
            });
            node.replaceChild(frag, n);
          } else if (n.nodeType === 1) walk(n);
        });
      };
      walk(el);
    });

    // Reveal on scroll
    const items = document.querySelectorAll<HTMLElement>(".reveal, .split");
    if ("IntersectionObserver" in window) {
      const io = new IntersectionObserver(
        (entries) => {
          entries.forEach((e) => {
            if (e.isIntersecting) {
              e.target.classList.add("in");
              io.unobserve(e.target);
            }
          });
        },
        { threshold: 0.15, rootMargin: "0px 0px -40px 0px" },
      );
      items.forEach((el) => {
        const sib = el.parentElement ? Array.prototype.indexOf.call(el.parentElement.children, el) : 0;
        if (el.classList.contains("reveal")) el.style.transitionDelay = `${Math.min(sib, 6) * 0.07}s`;
        io.observe(el);
      });
      cleanups.push(() => io.disconnect());
    } else items.forEach((el) => el.classList.add("in"));

    // Subtle portrait parallax on pointer (homepage)
    const portrait = document.querySelector<HTMLElement>(".portrait");
    const hero = document.querySelector<HTMLElement>(".hero");
    if (portrait && hero && finePointer && !reduced) {
      const move = (e: MouseEvent) => {
        const x = (e.clientX / window.innerWidth - 0.5) * 2;
        const y = (e.clientY / window.innerHeight - 0.5) * 2;
        portrait.style.transform = `perspective(900px) rotateY(${(x * 6).toFixed(2)}deg) rotateX(${(-y * 6).toFixed(2)}deg) translate(${(x * 8).toFixed(1)}px,${(y * 8).toFixed(1)}px)`;
      };
      hero.addEventListener("mousemove", move);
      portrait.style.transition = "transform .8s cubic-bezier(.2,.7,.1,1)";
      cleanups.push(() => hero.removeEventListener("mousemove", move));
    }

    // Jump to #section after client navigation (smooth scrolling would otherwise stop short).
    // Otherwise, after clicking a link to another page, start the new page at the top.
    // Back/forward keeps the browser's own scroll restoration.
    const linkNav = navigatedByLink;
    navigatedByLink = false;
    if (location.hash) {
      const target = hashTarget(location.hash);
      const raf = requestAnimationFrame(() => target?.scrollIntoView({ behavior: "instant" as ScrollBehavior }));
      cleanups.push(() => cancelAnimationFrame(raf));
    } else if (linkNav) {
      window.scrollTo({ top: 0, left: 0, behavior: "instant" as ScrollBehavior });
      nav?.classList.remove("hide");
    }

    return () => cleanups.forEach((fn) => fn());
  }, [pathname]);

  return null;
}
