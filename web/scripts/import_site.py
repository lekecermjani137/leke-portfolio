"""Import the static leke.dev pages into content/pages.json for the Next.js app.

Run from web/:  python3 -I scripts/import_site.py
Reads the generated HTML at the repo root (built by _build/build.py) and keeps,
per page: head metadata, preloads, JSON-LD and the <body> markup minus scripts
(page behaviour is re-implemented in components/Enhance.tsx).
"""
import html, json, os, re, shutil

WEB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(WEB)

def attrs(s):
    return {k: html.unescape(v) for k, v in re.findall(r'([\w:-]+)="([^"]*)"', s)}

def page_files():
    out = {"/": "index.html", "/sq/": "sq/index.html"}
    for d, _, files in os.walk(ROOT):
        rel = os.path.relpath(d, ROOT)
        if rel == "." or rel.split(os.sep)[0] in {"web", "node_modules", "audit", "crawl", "pdfwork", "audit-v2", "audit-v3", "_build", "assets", "images", ".git", ".claude"}:
            continue
        if "index.html" in files:
            out["/" + rel.replace(os.sep, "/") + "/"] = os.path.join(rel, "index.html")
    return out

def parse(path, f):
    src = open(os.path.join(ROOT, f), encoding="utf-8").read()
    head, body = src.split("</head>", 1)
    lang = re.search(r'<html lang="([^"]+)"', src).group(1)
    jsonld = [m.strip() for m in re.findall(r'<script type="application/ld\+json">(.*?)</script>', head, re.S)]
    for j in jsonld: json.loads(j)
    head_ns = re.sub(r"<script.*?</script>", "", head, flags=re.S)
    meta, og, tw, other, preloads, hreflang, icons = {}, {}, {}, {}, [], [], []
    canonical = manifest = None
    for tag, a in re.findall(r"<(meta|link)\s([^>]*)>", head_ns):
        a = attrs(a)
        if tag == "meta":
            k, v = a.get("name") or a.get("property"), a.get("content")
            if not k: continue
            if k.startswith("og:") or k.startswith("profile:"):
                if k in og: og[k] = (og[k] if isinstance(og[k], list) else [og[k]]) + [v]
                else: og[k] = v
            elif k.startswith("twitter:"): tw[k] = v
            elif k in ("description", "author", "robots", "theme-color", "viewport"): meta[k] = v
            else: other[k] = v
        else:
            rel = a.get("rel")
            if rel == "canonical": canonical = a["href"]
            elif rel == "alternate" and "hreflang" in a: hreflang.append([a["hreflang"], a["href"]])
            elif rel == "preload": preloads.append({k: a[k] for k in ("href", "as", "type", "fetchpriority") if k in a} | ({"crossorigin": True} if "crossorigin" in head_ns.split(a["href"], 1)[1].split(">", 1)[0] else {}))
            elif rel == "manifest": manifest = a["href"]
            elif rel in ("icon", "apple-touch-icon"): icons.append({k: a[k] for k in ("rel", "href", "sizes", "type") if k in a})
    title = html.unescape(re.search(r"<title>(.*?)</title>", head, re.S).group(1))
    body = body.split("<body>", 1)[1].rsplit("</body>", 1)[0]
    body = re.sub(r"\s*<script\b.*?</script>", "", body, flags=re.S).strip()
    return dict(path=path, lang=lang, title=title, meta=meta, og=og, twitter=tw, other=other,
                canonical=canonical, hreflang=hreflang, preloads=preloads, icons=icons,
                manifest=manifest, jsonld=jsonld, body=body)

pages = [parse(p, f) for p, f in sorted(page_files().items())]
os.makedirs(os.path.join(WEB, "content"), exist_ok=True)
json.dump(pages, open(os.path.join(WEB, "content/pages.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(parse("/404/", "404.html"), open(os.path.join(WEB, "content/not-found.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# static files
pub = os.path.join(WEB, "public")
for name in os.listdir(pub):
    p = os.path.join(pub, name)
    shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
for d in ("assets/fonts", "images"):
    shutil.copytree(os.path.join(ROOT, d), os.path.join(pub, d))
for f in ("favicon.ico", "favicon.svg", "apple-touch-icon.png", "site.webmanifest", "robots.txt", "sitemap.xml", "llms.txt"):
    shutil.copy2(os.path.join(ROOT, f), pub)
# Styled sitemap view: fill page names into the XSL template from each page's title.
def xml_esc(t): return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")
labels = "\n".join(
    f'      <xsl:when test="$path = \'{p["path"]}\'">{xml_esc(p["title"].split(" | ")[0])}</xsl:when>' for p in pages)
xsl = open(os.path.join(ROOT, "sitemap.xsl"), encoding="utf-8").read().replace("<!--LABELS-->", labels)
open(os.path.join(pub, "sitemap.xsl"), "w", encoding="utf-8").write(xsl)
sm = open(os.path.join(pub, "sitemap.xml"), encoding="utf-8").read()
if "xml-stylesheet" not in sm:
    sm = sm.replace("?>\n", '?>\n<?xml-stylesheet type="text/xsl" href="/sitemap.xsl"?>\n', 1)
    open(os.path.join(pub, "sitemap.xml"), "w", encoding="utf-8").write(sm)
# Chrome no longer runs XSLT, so pre-render the styled view; the Worker serves it
# at /sitemap.xml to browsers (Sec-Fetch-Dest: document) and XML to crawlers.
import subprocess
html_view = subprocess.run(["xsltproc", os.path.join(pub, "sitemap.xsl"), os.path.join(pub, "sitemap.xml")],
                           check=True, capture_output=True, text=True).stdout
os.makedirs(os.path.join(pub, "_sitemap"), exist_ok=True)
open(os.path.join(pub, "_sitemap", "index.html"), "w", encoding="utf-8").write("<!DOCTYPE html>\n" + html_view.split("\n", 1)[1] if html_view.lstrip().startswith("<!DOCTYPE") else "<!DOCTYPE html>\n" + html_view)
# web/styles/site.css is the site's design (edited directly since the green and gold
# redesign); don't overwrite it with the old static site's assets/site.css.
print(len(pages), "pages:", " ".join(p["path"] for p in pages))
