"""Shared layout for leke.dev subpages. Run: python3 _build/build.py"""
import json, os, re, html as H
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://leke.dev"
PERSON = SITE + "/#person"
TODAY = "2026-11-26"
MODIFIED = "2026-12-17"  # dateModified for service pages (shown on the page too)
MODIFIED_LABEL = "December 17, 2026"
OGI = SITE + "/images/og-leke-cermjani-web-developer-kosovo.jpg"

SAME_AS = ["https://www.linkedin.com/in/lekecermjani", "https://github.com/lekecermjani137", "https://www.facebook.com/lekecermjani/", "https://www.instagram.com/lekcermjani/"]
SAME_AS_NAMES = ["LinkedIn", "GitHub", "Facebook", "Instagram"]

def site_nodes():
    """Minimal WebSite and Person nodes so @id references resolve on every subpage."""
    return [{"@type":"WebSite","@id":SITE+"/#website","url":SITE+"/","name":"Leke Cermjani","inLanguage":"en","publisher":{"@id":PERSON}},
            {"@type":"Person","@id":PERSON,"name":"Leke Cermjani","url":SITE+"/","jobTitle":"Web Developer",
             "description":"Web developer in Prishtina, Kosovo, building custom WordPress themes, ACF-powered sites and WooCommerce stores.",
             "image":SITE+"/images/leke-cermjani-web-developer-kosovo.jpg",
             "address":{"@type":"PostalAddress","addressLocality":"Prishtina","addressCountry":"XK"},
             "worksFor":{"@type":"Organization","name":"Hennessey Digital","url":"https://hennessey.com/"},
             "alumniOf":{"@type":"CollegeOrUniversity","name":"University of Business and Technology","url":"https://www.ubt-uni.net/"},
             "knowsAbout":["WordPress","Custom WordPress themes","Advanced Custom Fields","WooCommerce","PHP","JavaScript","Figma to WordPress","Core Web Vitals","Technical SEO"],
             "sameAs":SAME_AS}]

def img_slug(path): return path.strip("/").replace("/", "-")
def img_url(path): return f"{SITE}/images/og/{img_slug(path)}.jpg"

EXTRA_CSS = r"""
/* ---------- subpages ---------- */
.page-hero{padding:clamp(140px,16vw,200px) 0 clamp(56px,7vw,96px);position:relative;overflow:hidden}
.page-hero::before{content:"";position:absolute;inset:auto -10% -60% auto;width:60vw;height:60vw;border-radius:50%;background:radial-gradient(circle,rgba(201,168,76,.10),transparent 62%);pointer-events:none}
.page-hero h1{font-size:clamp(44px,7vw,96px);font-weight:400;letter-spacing:-.02em;line-height:1;max-width:14ch}
.page-hero .lede{opacity:1;animation:none;margin-bottom:36px}
.page-hero .role{opacity:1;animation:none}
.crumbs{font-size:14px;color:rgba(248,245,239,.55);margin:0 0 26px}
.crumbs ol{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:6px}
.crumbs li+li::before{content:"/";margin-right:6px;color:rgba(201,168,76,.6)}
.crumbs a{color:inherit;text-decoration:none}.crumbs a:hover{color:var(--gold)}
.meta-line{font-size:14px;color:rgba(248,245,239,.6);margin:0}
.prose{max-width:46rem}
.prose h2{font-size:clamp(30px,3.6vw,44px);letter-spacing:-.01em;margin:2.2em 0 .5em}
.prose h2:first-child{margin-top:0}
.prose h3{font-size:clamp(22px,2.2vw,27px);margin:1.8em 0 .4em}
.prose p,.prose li{color:#2f2f2f}
.prose p{margin:0 0 1.15em}
.prose ul,.prose ol{padding-left:1.3em;margin:0 0 1.3em}
.prose li{margin:.35em 0}
.prose a{color:#7a5f17;text-underline-offset:3px}
.prose a:hover{color:var(--noir)}
.prose strong{font-weight:500;color:var(--noir)}
.prose table{width:100%;border-collapse:collapse;margin:1.4em 0 1.8em;font-size:15.5px}
.prose th,.prose td{text-align:left;padding:12px 14px;border-bottom:1px solid rgba(17,17,17,.14);vertical-align:top}
.prose th{font-weight:500;background:rgba(201,168,76,.14)}
.prose .answer{font-size:clamp(19px,1.8vw,22px);font-family:var(--serif);line-height:1.5;color:var(--noir);border-left:2px solid var(--gold);padding-left:22px;margin:0 0 1.6em}
.prose code{font-size:.9em;background:rgba(17,17,17,.06);padding:2px 6px;border-radius:4px}
.prose pre{background:var(--noir);color:var(--champagne);padding:20px 22px;border-radius:8px;overflow:auto;font-size:14px;line-height:1.55;margin:0 0 1.6em}
.prose pre code{background:none;padding:0;color:inherit}
.layout{display:grid;grid-template-columns:200px 1fr;gap:32px}
.toc{font-size:14px;position:sticky;top:110px;align-self:start}
.toc b{display:block;color:#735a1b;font-weight:400;margin-bottom:10px}
.toc ol{list-style:none;margin:0;padding:0;display:grid;gap:8px}
.toc a{color:#555;text-decoration:none}.toc a:hover{color:var(--noir)}
.author{display:flex;gap:18px;align-items:center;margin-top:3em;padding-top:2em;border-top:1px solid rgba(17,17,17,.14)}
.author img{width:64px;height:64px;border-radius:50%;object-fit:cover}
.author p{margin:0;font-size:15px}
.cards{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:22px}
.cards a{display:block;height:100%;padding:28px 26px 30px;border:1px solid rgba(232,214,179,.2);border-radius:6px;text-decoration:none;transition:border-color .3s,transform .3s}
.cards a:hover{border-color:var(--gold);transform:translateY(-3px)}
.cards h2,.cards h3{font-size:clamp(22px,2.1vw,27px);margin:0 0 10px;color:var(--ivory)}
.cards p{margin:0;color:rgba(248,245,239,.7);font-size:16px}
.cards .kicker{display:block;font-size:13px;color:var(--gold);margin-bottom:12px;letter-spacing:.04em}
.light .cards a{border-color:rgba(17,17,17,.15)}.light .cards h2,.light .cards h3{color:var(--noir)}.light .cards p{color:#3b3b3b}
.cta-band{text-align:left}
.cta-band h2{font-size:clamp(36px,5.6vw,76px);font-weight:400;letter-spacing:-.02em;line-height:1;max-width:16ch}
.cta-band h2 em{color:var(--gold)}
.cta-band .contact-row{margin-top:40px}
.lang a{border:1px solid rgba(201,168,76,.5);border-radius:999px;padding:3px 10px !important;font-size:13px !important}
.lang a::after{display:none}
footer nav a{color:inherit;text-decoration:none;margin-left:18px;display:inline-block;padding:8px 0}
footer nav a:hover{color:var(--gold)}
.hero-fig{margin:44px 0 0;max-width:880px}.hero-fig img{display:block;width:100%;height:auto;border-radius:8px;border:1px solid rgba(232,214,179,.22)}
@media (max-width:960px){.layout{grid-template-columns:1fr}.toc{position:static;display:none}}
.layout>*{min-width:0}.prose{overflow-wrap:break-word}
@media (max-width:700px){.prose table{display:block;overflow-x:auto;-webkit-overflow-scrolling:touch}.prose pre{margin-left:-6px;margin-right:-6px;padding:16px}}
.blog-index .cards{grid-template-columns:repeat(2,minmax(0,1fr))}@media (max-width:760px){.blog-index .cards{grid-template-columns:1fr}}
.blog-cta{margin:clamp(48px,6vw,72px) 0 0;color:#3b3b3b}.blog-cta a{color:#735a1b}
"""

SITE_JS = r"""(function(){
  var y=document.getElementById('yr'); if(y) y.textContent=new Date().getFullYear();
  var nav=document.getElementById('nav'), btn=document.getElementById('menuBtn');
  function onScroll(){ nav.classList.toggle('scrolled', window.scrollY>20); }
  window.addEventListener('scroll', onScroll, {passive:true}); onScroll();
  function closeMenu(){ nav.classList.remove('open'); document.body.style.overflow=''; btn.setAttribute('aria-expanded',false); btn.setAttribute('aria-label','Open menu'); }
  btn.addEventListener('click', function(){ var o=nav.classList.toggle('open'); document.body.style.overflow=o?'hidden':''; btn.setAttribute('aria-expanded',o); btn.setAttribute('aria-label',o?'Close menu':'Open menu'); });
  document.querySelectorAll('#menu a').forEach(function(a){ a.addEventListener('click', closeMenu); });
  document.addEventListener('keydown', function(e){ if(e.key==='Escape' && nav.classList.contains('open')){ closeMenu(); btn.focus(); } });
  window.addEventListener('resize', function(){ if(window.innerWidth>720) closeMenu(); });
})();
"""

def build_assets():
    idx = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
    i = idx.index("<style>\n:root"); j = idx.index("</style>", i)
    css = open(os.path.join(ROOT, "assets/fonts/fonts.css"), encoding="utf-8").read() + idx[i+len("<style>\n"):j] + EXTRA_CSS
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    open(os.path.join(ROOT, "assets/site.css"), "w", encoding="utf-8").write(css)
    open(os.path.join(ROOT, "assets/site.js"), "w", encoding="utf-8").write(SITE_JS)

NAV = {
 "en": [("/#about","About"),("/services/","Services"),("/#work","Work"),("/blog/","Blog"),("/#faq","FAQ"),("/#contact","Contact")],
 "sq": [("/sq/#about","Rreth meje"),("/sq/#services","Shërbimet"),("/sq/#work","Punët"),("/sq/#faq","Pyetje"),("/sq/#contact","Kontakt")],
}
FOOT = {
 "en": ("Web developer in Kosovo · WordPress, Prishtina", [("/services/","Services"),("/wordpress-developer-kosovo/","WordPress developer Kosovo"),("/blog/","Blog"),("/#contact","Contact")]),
 "sq": ("Web developer në Kosovë · WordPress, Prishtinë", [("/sq/krijimi-i-faqeve-te-internetit/","Faqe interneti"),("/sq/zhvillues-wordpress-kosove/","WordPress"),("/sq/dyqan-online/","Dyqan online"),("/sq/sa-kushton-nje-faqe-interneti-ne-kosove/","Çmimet"),("/sq/#faq","Pyetje"),("/sq/#contact","Kontakt"),("/","English")]),
}

# Interface text around the page content
UI = {
 "en": dict(skip="Skip to content", home="/", home_label="leke.dev, Leke Cermjani, home", menu="Open menu", cta="Have a site in mind? <em>Let’s talk.</em>",
            email="Send an email", call="Call", work="See my work", work_url="/#work", social="Social profiles"),
 "sq": dict(skip="Kalo te përmbajtja", home="/sq/", home_label="leke.dev, Leke Cermjani, kryefaqja", menu="Hap menynë", cta="Keni një projekt në mendje? <em>Le të flasim.</em>",
            email="Dërgo email", call="Telefono", work="Shiko punët e mia", work_url="/sq/#work", social="Profilet sociale"),
}

BRIEF = {
 "en": """<form class="brief" aria-label="Describe your project">
        <label>Name<input name="name" type="text" autocomplete="name" maxlength="80" required></label>
        <label>What do you need?<select name="type"><option>Custom WordPress theme</option><option>Figma to WordPress</option><option>WooCommerce store</option><option>Fixes to an existing site</option><option>Something else</option></select></label>
        <label class="full">Message<textarea name="message" rows="4" maxlength="1200" placeholder="What the site is for, pages you need, deadline…" required></textarea></label>
        <div class="full brief-send"><button class="btn solid" type="submit" value="whatsapp">Send with WhatsApp</button><button class="btn ghost" type="submit" value="email">Send by email</button></div>
        <p class="full">Opens WhatsApp or your email app with the message ready. Nothing is stored on this site.</p>
      </form>""",
 "sq": """<form class="brief" aria-label="Përshkruani projektin">
        <label>Emri<input name="name" type="text" autocomplete="name" maxlength="80" required></label>
        <label>Çfarë ju duhet?<select name="type"><option>Faqe e thjeshtë</option><option>Faqe me WordPress</option><option>Dyqan online</option><option>Rregullim i faqes ekzistuese</option><option>Diçka tjetër</option></select></label>
        <label class="full">Përshkrimi<textarea name="message" rows="4" maxlength="1200" placeholder="Çfarë bën biznesi, sa faqe ju duhen, afati…" required></textarea></label>
        <div class="full brief-send"><button class="btn solid" type="submit" value="whatsapp">Dërgo me WhatsApp</button><button class="btn ghost" type="submit" value="email">Dërgo me email</button></div>
        <p class="full">Hap WhatsApp-in ose emailin tuaj me mesazhin gati. Kjo faqe nuk ruan asgjë.</p>
      </form>""",
}

def esc(s): return H.escape(s, quote=True)

def breadcrumb_ld(items):
    return {"@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":i+1,"name":n,"item":SITE+u} for i,(u,n) in enumerate(items)]}

def crumbs_html(items):
    lis=[]
    for i,(u,n) in enumerate(items):
        lis.append(f'<li><a href="{u}">{esc(n)}</a></li>' if i<len(items)-1 else f'<li aria-current="page">{esc(n)}</li>')
    return '<nav class="crumbs" aria-label="Breadcrumb"><ol>'+''.join(lis)+'</ol></nav>'

def page(*, path, title, desc, eyebrow, h1, lede, body, ld_nodes, crumbs, lang="en",
         alternates=None, og_type="website", meta_line="", ctas=True, image_alt=None, hero_fig=True):
    url = SITE + path; t = UI[lang]
    ogi = img_url(path) if image_alt else OGI
    fig = ""
    if image_alt and hero_fig:
        sl = img_slug(path)
        fig = (f'<figure class="hero-fig"><picture><source type="image/webp" srcset="/images/og/{sl}-720.webp 720w, /images/og/{sl}.webp 1200w" sizes="(max-width:940px) calc(100vw - 44px), 900px">'
               f'<img src="/images/og/{sl}.jpg" alt="{esc(image_alt)}" width="1200" height="630" decoding="async"></picture></figure>')
    alt = ""
    if alternates:
        for hl,u in alternates: alt += f'<link rel="alternate" hreflang="{hl}" href="{SITE+u}">\n'
    nav = "\n".join(f'        <li><a href="{u}">{n}</a></li>' for u,n in NAV[lang])
    other = dict(alternates or []).get("sq" if lang=="en" else "en")  # the same page in the other language, if there is one
    lang_link = '<li class="lang"><a href="%s" hreflang="sq" lang="sq">SQ</a></li>' % (other or "/sq/") if lang=="en" else '<li class="lang"><a href="%s" hreflang="en" lang="en">EN</a></li>' % (other or "/")
    ft, flinks = FOOT[lang]
    fnav = "".join(f'<a href="{u}">{n}</a>' for u,n in flinks)
    social = f'<nav aria-label="{t["social"]}" class="social">' + "".join(
        f'<a href="{u}" rel="me noopener">{n}</a>' for u, n in zip(SAME_AS, SAME_AS_NAMES)) + '</nav>'
    if 'class="answer"' in body:
        for n in ld_nodes:
            if n.get("@type") in ("WebPage", "CollectionPage", "BlogPosting"):
                n.setdefault("speakable", {"@type": "SpeakableSpecification", "cssSelector": [".prose .answer"]})
    graph = {"@context":"https://schema.org","@graph":[breadcrumb_ld(crumbs)]+ld_nodes+site_nodes()}
    cta = ""
    # The project form goes on service pages and Albanian pages; posts keep the buttons only.
    brief = "\n      " + BRIEF[lang] if not path.startswith("/blog/") else ""
    if ctas:
        cta = f'''
  <section class="sec contact cta-band">
    <div class="wrap">
      <h2>{t["cta"]}</h2>
      <div class="contact-row">
        <a class="btn solid" href="mailto:lekecermjani@gmail.com">{t["email"]}</a>
        <a class="btn ghost" href="https://wa.me/38345665669" target="_blank" rel="noopener">WhatsApp</a>
        <a class="btn ghost" href="tel:+38345665669">{t["call"]} +383 45 665 669</a>
        <a class="btn ghost" href="{t["work_url"]}">{t["work"]}</a>
      </div>{brief}
    </div>
  </section>'''
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="author" content="Leke Cermjani">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#001B08">
<link rel="canonical" href="{url}">
{alt}<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="Leke Cermjani">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="{ogi}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="{'en_US' if lang=='en' else 'sq_AL'}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{ogi}">
<meta property="og:image:alt" content="{esc(image_alt or title)}">
<script type="application/ld+json">
{json.dumps(graph, ensure_ascii=False, indent=1)}
</script>
<link rel="preload" href="/assets/fonts/playfair-display-normal-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/roboto-normal-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/site.css">
</head>
<body>
<a class="skip" href="#main">{t["skip"]}</a>
<header class="nav" id="nav">
  <div class="wrap">
    <a href="{t["home"]}" class="mono" aria-label="{t["home_label"]}"><img class="logo-full" src="/images/logo-nav.webp" alt="" width="216" height="168"></a>
    <nav aria-label="Main">
      <ul id="menu">
{nav}
        {lang_link}
      </ul>
    </nav>
    <button class="menu-btn" id="menuBtn" aria-label="{t["menu"]}" aria-expanded="false" aria-controls="menu"><i></i><i></i></button>
  </div>
</header>

<main id="main">
  <section class="page-hero">
    <div class="wrap">
      {crumbs_html(crumbs)}
      <p class="role">{esc(eyebrow)}</p>
      <h1>{h1}</h1>
      <p class="lede">{lede}</p>
      {f'<p class="meta-line">{meta_line}</p>' if meta_line else ''}
      {fig}
    </div>
  </section>
{body}
{cta}
</main>

<footer>
  <div class="wrap"><span>© <span id="yr">2026</span> Leke Cermjani</span><span>{ft}</span>
    <nav aria-label="Footer">{fnav}</nav>{social}</div>
</footer>
<script src="/assets/site.js" defer></script>
</body>
</html>
'''

def write(path, content):
    fp = os.path.join(ROOT, path.strip("/"), "index.html") if path.endswith("/") else os.path.join(ROOT, path.strip("/"))
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, "w", encoding="utf-8").write(content)
    return fp

def faq_html(faq):
    return "\n".join(f'<h3>{esc(q)}</h3>\n<p>{a}</p>' for q,a in faq)

def faq_ld(url, faq):
    strip = lambda s: re.sub(r"<[^>]+>","",s)
    return {"@type":"FAQPage","@id":url+"#faq","mainEntity":[
        {"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":strip(a)}} for q,a in faq]}

def author_html():
    return '''<div class="author"><img src="/images/leke-cermjani-web-developer-kosovo.webp" alt="Leke Cermjani" width="64" height="64" loading="lazy"><p><strong>Leke Cermjani</strong> is a web developer in Prishtina, Kosovo, building custom WordPress themes, ACF-powered sites and WooCommerce stores since 2020. <a href="/">More about Leke</a></p></div>'''
