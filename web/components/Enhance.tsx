"use client";

import { useEffect } from "react";
import { usePathname, useRouter } from "next/navigation";

/**
 * Page behaviour for the imported markup (menu, reveal-on-scroll, split headings,
 * timeline, portrait parallax) plus client-side navigation: clicks on internal
 * links are routed through the Next.js router, so changing page doesn't reload.
 * Re-runs on every route change because the page markup is replaced.
 */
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
      // With a #hash, Enhance scrolls to the section once the new page is in place.
      router.push(url.pathname + url.search + url.hash, { scroll: !url.hash });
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

    document.addEventListener("click", onClick);
    document.addEventListener("mouseover", onIntent, { passive: true });
    document.addEventListener("touchstart", onIntent, { passive: true });
    return () => {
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
    const onScroll = () => {
      nav?.classList.toggle("scrolled", window.scrollY > 20);
      updateRail();
    };
    on("scroll", onScroll, { passive: true });
    on("resize", updateRail);
    onScroll();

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
        if (window.innerWidth > 720) closeMenu();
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
    if (portrait && hero && matchMedia("(pointer:fine)").matches && !matchMedia("(prefers-reduced-motion: reduce)").matches) {
      const move = (e: MouseEvent) => {
        const x = (e.clientX / window.innerWidth - 0.5) * 10;
        const y = (e.clientY / window.innerHeight - 0.5) * 10;
        portrait.style.transform = `translate(${x}px,${y}px)`;
      };
      hero.addEventListener("mousemove", move);
      portrait.style.transition = "transform .8s cubic-bezier(.2,.7,.1,1)";
      cleanups.push(() => hero.removeEventListener("mousemove", move));
    }

    // Jump to #section after client navigation (smooth scrolling would otherwise stop short).
    if (location.hash) {
      const id = decodeURIComponent(location.hash.slice(1));
      const raf = requestAnimationFrame(() => document.getElementById(id)?.scrollIntoView({ behavior: "instant" as ScrollBehavior }));
      cleanups.push(() => cancelAnimationFrame(raf));
    }

    return () => cleanups.forEach((fn) => fn());
  }, [pathname]);

  return null;
}
