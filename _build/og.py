"""Renders the per-page images in /images/og/ (1200x630, used in the page hero and as og:image).
Run: python3 _build/og.py   (needs Google Chrome, sips and cwebp)"""
import os, subprocess, tempfile, html as H
from urllib.parse import quote
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "images", "og")
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
FONTS = "file://" + quote(os.path.join(ROOT, "assets", "fonts"))  # the path can contain spaces

IMGS = "file://" + quote(os.path.join(ROOT, "images"))

CSS = f"""
@font-face{{font-family:PF;src:url({FONTS}/playfair-display-normal-latin.woff2) format('woff2');font-weight:400 700}}
@font-face{{font-family:PF;font-style:italic;src:url({FONTS}/playfair-display-italic-latin.woff2) format('woff2');font-weight:400 500}}
@font-face{{font-family:RB;src:url({FONTS}/roboto-normal-latin.woff2) format('woff2');font-weight:300 500}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:1200px;height:630px;overflow:hidden}}
body{{background:radial-gradient(90% 120% at 100% 0%,#095531,transparent 60%),#001B08;color:#EDFAF2;font-family:RB,Arial,sans-serif;padding:56px 64px;position:relative}}
body::before{{content:"";position:absolute;right:-220px;bottom:-320px;width:760px;height:760px;border-radius:50%;background:radial-gradient(circle,rgba(237,192,106,.16),transparent 62%)}}
.k{{font-size:17px;letter-spacing:.14em;text-transform:uppercase;color:#EDC06A;margin-bottom:16px}}
h1{{font-family:PF,Georgia,serif;font-weight:500;font-size:50px;line-height:1.08;letter-spacing:-.01em;max-width:1000px}}
h1 em{{color:#EDC06A;font-style:italic}}
.foot{{position:absolute;left:64px;right:64px;bottom:40px;display:flex;justify-content:space-between;font-size:16px;color:rgba(237,250,242,.55)}}
.foot{{align-items:flex-end}}.foot .logo{{display:flex;align-items:center;gap:14px}}
.flow{{display:flex;gap:14px;margin-top:46px;align-items:stretch}}
.flow div{{flex:1;border:1px solid rgba(237,192,106,.28);border-radius:10px;padding:20px 18px;position:relative;background:rgba(255,255,255,.02)}}
.flow div+div::before{{content:"\\2192";position:absolute;left:-14px;top:50%;transform:translate(-50%,-50%);color:#EDC06A;font-size:20px}}
.flow i{{display:block;font-style:normal;color:#EDC06A;font-size:15px;margin-bottom:8px}}
.flow b{{display:block;font-family:PF,serif;font-weight:500;font-size:24px;margin-bottom:8px}}
.flow span{{font-size:15px;color:rgba(237,250,242,.7);line-height:1.4}}
table{{border-collapse:collapse;margin-top:34px;width:100%;font-size:19px}}
th,td{{text-align:left;padding:11px 16px;border-bottom:1px solid rgba(237,192,106,.2)}}
th{{color:#EDC06A;font-weight:500;font-size:16px;letter-spacing:.06em;text-transform:uppercase}}
td:first-child{{color:rgba(237,250,242,.65)}}
.grid{{display:grid;grid-template-columns:1fr 1fr;gap:12px 40px;margin-top:36px;font-size:21px}}
.grid div{{display:flex;gap:14px;align-items:baseline;border-bottom:1px solid rgba(237,192,106,.16);padding-bottom:10px}}
.grid em{{font-family:PF,serif;color:#EDC06A;font-style:normal;font-size:24px;min-width:28px}}
.metrics{{display:flex;gap:20px;margin-top:44px}}
.metrics div{{flex:1;border:1px solid rgba(237,192,106,.3);border-radius:12px;padding:24px 26px}}
.metrics b{{display:block;font-family:PF,serif;font-weight:500;font-size:64px;color:#EDC06A;line-height:1}}
.metrics strong{{display:block;font-size:22px;font-weight:500;margin:14px 0 6px}}
.metrics span{{font-size:16px;color:rgba(237,250,242,.7)}}
.tz{{margin-top:40px;position:relative}}
.tz .row{{display:flex;align-items:center;height:56px}}
.tz .lab{{width:250px;font-size:19px}}.tz .lab small{{display:block;font-size:14px;color:rgba(237,250,242,.55)}}
.tz .track{{flex:1;position:relative;height:30px;border-radius:6px;background:rgba(255,255,255,.04)}}
.tz .bar{{position:absolute;top:0;bottom:0;border-radius:6px;background:rgba(237,192,106,.35);border:1px solid #EDC06A}}
.tz .bar.me{{background:#EDC06A}}
.tz .axis{{display:flex;margin-left:250px;justify-content:space-between;font-size:14px;color:rgba(237,250,242,.5);margin-top:6px}}
.stack{{display:flex;gap:40px;margin-top:34px;align-items:flex-start}}
.page{{width:300px;border:1px solid rgba(237,192,106,.35);border-radius:10px;padding:14px;display:grid;gap:10px}}
.page div{{border-radius:6px;padding:12px 14px;font-size:16px;background:rgba(237,192,106,.12);border:1px solid rgba(237,192,106,.4)}}
.page div.h{{height:86px;background:rgba(237,192,106,.28)}}
.page div small{{display:block;color:rgba(237,250,242,.6);font-size:13px;margin-top:4px}}
.note{{flex:1;font-size:20px;line-height:1.55;color:rgba(237,250,242,.82)}}
.note code{{font-family:Menlo,monospace;font-size:17px;color:#F9D58A}}
.cols{{display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:38px}}
.cols div{{border:1px solid rgba(237,192,106,.3);border-radius:12px;padding:22px 24px}}
.cols b{{font-family:PF,serif;font-weight:500;font-size:28px;color:#EDC06A}}
.cols ul{{list-style:none;margin-top:12px;font-size:18px;line-height:1.7;color:rgba(237,250,242,.82)}}
.cols li::before{{content:"\\2014  ";color:#EDC06A}}
.devices{{display:flex;gap:26px;align-items:flex-end;margin-top:40px}}
.dev{{border:2px solid rgba(237,192,106,.5);border-radius:10px;padding:10px;display:grid;gap:7px;align-content:start}}
.dev div{{border-radius:4px;background:rgba(237,192,106,.22)}}
.dev p{{font-size:14px;color:rgba(237,250,242,.6);margin-top:4px;text-align:center}}
"""

def foot(right):
    return f'<div class="foot"><span class="logo"><img src="{IMGS}/logo-full.webp" height="92"></span><span>{right}</span></div>'

def flow(items):
    return '<div class="flow">' + "".join(f'<div><i>{i+1:02d}</i><b>{a}</b><span>{b}</span></div>' for i, (a, b) in enumerate(items)) + '</div>'

def table(head, rows):
    return ('<table><thead><tr>' + "".join(f'<th>{h}</th>' for h in head) + '</tr></thead><tbody>'
            + "".join('<tr>' + "".join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows) + '</tbody></table>')

def grid(items):
    return '<div class="grid">' + "".join(f'<div><em>{i+1}</em>{t}</div>' for i, t in enumerate(items)) + '</div>'

def tz():
    # winter (standard) time, 9:00-17:00 local, plotted on a UTC axis from 06:00 to 24:00
    lo, hi = 6, 24
    def bar(a, b, me=False):
        l = (a - lo) / (hi - lo) * 100; w = (b - a) / (hi - lo) * 100
        return f'<div class="bar{" me" if me else ""}" style="left:{l}%;width:{w}%"></div>'
    rows = [("Prishtina", "CET, UTC+1", 8, 16, True), ("London", "GMT, UTC+0", 9, 17, False), ("New York", "EST, UTC&minus;5", 14, 22, False)]
    out = '<div class="tz">' + "".join(f'<div class="row"><div class="lab">{n}<small>{z} &middot; 9:00&ndash;17:00</small></div><div class="track">{bar(a, b, me)}</div></div>' for n, z, a, b, me in rows)
    out += '<div class="axis">' + "".join(f'<span>{h:02d}:00</span>' for h in range(lo, hi + 1, 3)) + '</div><div class="axis" style="justify-content:flex-end"><span>UTC, winter time</span></div></div>'
    return out

def devices():
    def dev(w, h, cols, label):
        blocks = "".join(f'<div style="height:{x}px;grid-column:span {c}"></div>' for x, c in cols)
        n = max(c for _, c in cols)
        return f'<div><div class="dev" style="width:{w}px;height:{h}px;grid-template-columns:repeat({n},1fr)">{blocks}</div><p>{label}</p></div>'
    return ('<div class="devices">'
            + '<div class="cols" style="margin:0;grid-template-columns:1fr;width:300px"><div><b>Figma</b><ul><li>Frames per breakpoint</li><li>Styles &amp; components</li><li>Exported assets</li></ul></div></div>'
            + '<div style="font-size:40px;color:#EDC06A;align-self:center">&rarr;</div>'
            + dev(380, 250, [(60, 2), (90, 1), (90, 1), (40, 2)], "Desktop")
            + dev(190, 250, [(50, 1), (70, 1), (60, 1), (30, 1)], "Tablet")
            + dev(110, 200, [(40, 1), (55, 1), (55, 1), (20, 1)], "Mobile")
            + '</div>')

IMAGES = {
 "wordpress-developer-kosovo": ("WordPress developer in Kosovo", "Working hours that <em>overlap</em> with Europe and the US.", tz(), "Leke Cermjani &middot; Prishtina, Kosovo"),
 "services-custom-wordpress-theme-development": ("Service", "Custom WordPress theme <em>development</em>.",
    flow([("Design", "Figma or Adobe XD file, or a brief"), ("Theme build", "HTML, SCSS, JavaScript, PHP"), ("ACF fields", "Editable sections &amp; post types"), ("Speed &amp; SEO", "Core Web Vitals, schema"), ("Launch", "Tested, live, handed over")]), "Hand-coded, editable, fast"),
 "services-woocommerce-development": ("Service", "WooCommerce <em>development</em>.",
    flow([("Shop", "Branded product listings"), ("Product", "Custom product templates"), ("Cart", "Clear totals &amp; upsells"), ("Checkout", "Simplified, on-brand steps"), ("Emails", "Styled order notifications")]), "Custom templates for every step"),
 "services-figma-to-wordpress": ("Service", "Figma &amp; Adobe XD to <em>WordPress</em>.", devices(), "Responsive, pixel-accurate, editable"),
 "sq-sa-kushton-nje-faqe-interneti-ne-kosove": ("Udhëzues", "Sa kushton një faqe <em>interneti</em> në Kosovë?",
    '<div class="metrics"><div><b>200 €</b><strong>Faqe e thjeshtë</strong><span>nga rreth</span></div><div><b>500 €</b><strong>Faqe WordPress</strong><span>nga rreth</span></div><div><b>1.000 €</b><strong>Dyqan online</strong><span>nga rreth</span></div></div>', "Çmime fillestare"),
 "sq-krijimi-i-faqeve-te-internetit": ("Shërbim", "Krijimi i faqeve të <em>internetit</em>.",
    flow([("Biseda", "Biznesi, faqet, afati"), ("Oferta", "Çmim fiks me afat"), ("Ndërtimi", "Për telefon dhe kompjuter"), ("Prova", "Komentet tuaja"), ("Lansimi", "Në domainin tuaj")]), "Prishtinë, Kosovë"),
 "sq-zhvillues-wordpress-kosove": ("Shërbim", "Zhvillues <em>WordPress</em> në Kosovë.",
    grid(["Tema me porosi", "Nga Figma në WordPress", "Përmbajtje me ACF", "Dyqane WooCommerce", "Core Web Vitals", "SEO teknike"]), "Leke Cermjani &middot; Prishtinë"),
 "sq-dyqan-online": ("Shërbim", "Dyqan online me <em>WooCommerce</em>.",
    flow([("Katalogu", "Kategori dhe filtra"), ("Produkti", "Foto, çmim, variante"), ("Shporta", "Totale të qarta"), ("Porosia", "Hapa të shkurtër"), ("Dërgesa", "Zona dhe tarifa")]), "Nga katalogu te dërgesa"),
 "services": ("Services", "WordPress development <em>services</em>.",
    grid(["Custom WordPress themes", "WooCommerce stores", "Figma &amp; Adobe XD to WordPress", "WordPress developer in Kosovo", "ACF flexible content &amp; blocks", "Speed &amp; technical SEO"]), "Leke Cermjani &middot; web developer"),
 "blog": ("Blog", "Notes on WordPress <em>development</em>.",
    grid(["Figma to WordPress handoff", "WooCommerce checkout", "ACF blocks vs. flexible content", "Core Web Vitals checklist", "Custom theme vs. page builder", "ACF flexible content guide", "Why hire in Kosovo", "How to hire in Kosovo"]), "Practical guides by Leke Cermjani"),
 "blog-custom-wordpress-theme-vs-page-builder": ("Blog", "Custom WordPress theme vs. <em>page builder</em>.",
    table(["", "Custom theme + ACF", "Page builder"], [["Code loaded", "Only what the design needs", "Framework plus widgets"], ["Editing", "Structured, on-brand", "Full visual freedom"], ["New layouts", "Added by a developer", "Built by editors"], ["Upfront cost", "Higher", "Lower for simple sites"], ["Maintenance", "Fewer dependencies", "Tied to the builder"]]), "Speed, editing, cost compared"),
 "blog-acf-flexible-content-guide": ("Blog", "ACF flexible content: a <em>practical guide</em>.",
    '<div class="stack"><div class="page"><div class="h">Hero<small>heading, text, image, button</small></div><div>Text &amp; image<small>content, image, alignment</small></div><div>Call to action<small>heading, link</small></div></div><div class="note">One <code>sections</code> field, one layout per section type. Editors add, fill in and reorder rows; the theme renders each row with <code>get_template_part()</code>.</div></div>', "Plan, register, render"),
 "blog-how-to-hire-a-web-developer-in-kosovo": ("Blog", "How to hire a web developer in <em>Kosovo</em>.",
    flow([("Scope", "Pages, features, deadline"), ("Platform", "WordPress, WooCommerce"), ("Portfolio", "Live sites, real role"), ("Questions", "Code, ownership, support"), ("Terms", "Milestones in writing")]), "A practical checklist"),
 "blog-why-hire-a-web-developer-in-kosovo": ("Blog", "Why hire a web developer in <em>Kosovo</em>.",
    grid(["Time-zone overlap", "Payments in euros", "Competitive rates", "English &amp; Albanian", "Remote-team experience", "Local market knowledge", "Skills beyond WordPress", "A long-term partner"]), "8 benefits for businesses"),
 "blog-wordpress-core-web-vitals-checklist": ("Blog", "WordPress Core Web Vitals <em>checklist</em>.",
    '<div class="metrics"><div><b>&le; 2.5 s</b><strong>LCP</strong><span>Largest Contentful Paint</span></div><div><b>&le; 200 ms</b><strong>INP</strong><span>Interaction to Next Paint</span></div><div><b>&le; 0.1</b><strong>CLS</strong><span>Cumulative Layout Shift</span></div></div>', "&ldquo;Good&rdquo; thresholds, 75th percentile &middot; source: web.dev"),
 "blog-woocommerce-checkout-customization": ("Blog", "WooCommerce checkout <em>customization</em>.",
    table(["", "Checkout block", "Classic checkout"], [["How to spot it", "Checkout block on the page", "[woocommerce_checkout]"], ["Layout", "Block editor", "Template overrides"], ["Fields", "Block settings &amp; APIs", "woocommerce_checkout_fields"], ["Classic PHP hooks", "Mostly not run", "Fully supported"]]), "Simplify, extend, brand, test"),
 "blog-figma-to-wordpress-handoff-checklist": ("Blog", "Figma to WordPress <em>handoff</em> checklist.",
    grid(["Structure the file", "Styles &amp; variables", "Sections as components", "Real content", "States &amp; interactions", "Assets &amp; fonts", "Share it correctly", "Build-ready file"]), "For designers handing off to developers"),
 "blog-acf-blocks-vs-flexible-content": ("Blog", "ACF blocks vs. <em>flexible content</em>.",
    '<div class="cols"><div><b>Flexible content</b><ul><li>Form fields under the title</li><li>Saved as post meta</li><li>Highest design consistency</li></ul></div><div><b>ACF blocks</b><ul><li>Visual blocks in the editor</li><li>Live preview on the canvas</li><li>Mix with core blocks</li></ul></div></div>', "Which should you use?"),
}

def render(slug, kicker, title, inner, right):
    doc = f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><p class="k">{kicker}</p><h1>{title}</h1>{inner}{foot(right)}</body></html>'
    with tempfile.TemporaryDirectory() as d:
        src = os.path.join(d, "i.html"); png = os.path.join(d, "i.png")
        open(src, "w", encoding="utf-8").write(doc)
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                        "--window-size=1200,630", "--virtual-time-budget=2000", f"--screenshot={png}", "file://" + src],
                       check=True, capture_output=True)
        jpg = os.path.join(OUT, slug + ".jpg"); webp = os.path.join(OUT, slug + ".webp")
        subprocess.run(["sips", "-s", "format", "jpeg", "-s", "formatOptions", "82", png, "--out", jpg], check=True, capture_output=True)
        subprocess.run(["cwebp", "-quiet", "-q", "80", png, "-o", webp], check=True, capture_output=True)
        subprocess.run(["cwebp", "-quiet", "-q", "78", "-resize", "720", "0", png, "-o", webp.replace(".webp", "-720.webp")], check=True, capture_output=True)
    return jpg

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(4) as pool:
        for path in pool.map(lambda kv: render(kv[0], *kv[1]), IMAGES.items()):
            print(path)
