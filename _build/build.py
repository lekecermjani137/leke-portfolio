import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout import *
import services, blog
build_assets()
urls=[]
for pg in services.pages + blog.posts_all:
    write(pg["path"], page(**pg)); urls.append(pg["path"])
print("\n".join(urls))

# ---- sitemap ----
# lastmod = date of the last commit that touched the page, or today if it has uncommitted changes
import subprocess, datetime
def lastmod(u):
    f = os.path.join(ROOT, u.lstrip("/"), "index.html")
    run = lambda *a: subprocess.run(["git", "-C", ROOT, *a], capture_output=True, text=True).stdout.strip()
    if run("status", "--porcelain", "--", f) or not run("log", "-1", "--format=%cs", "--", f):
        return datetime.date.today().isoformat()
    return run("log", "-1", "--format=%cs", "--", f)
IMG={pg["path"]: img_url(pg["path"]) for pg in services.pages+blog.posts_all if pg.get("image_alt")}
entries=[("/",[("en","/"),("sq","/sq/"),("x-default","/")]),("/sq/",[("en","/"),("sq","/sq/"),("x-default","/")])]+[(u,None) for u in urls]
xml=['<?xml version="1.0" encoding="UTF-8"?>','<?xml-stylesheet type="text/xsl" href="/sitemap.xsl"?>','<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">']
for u,alts in entries:
    xml.append('  <url>'); xml.append(f'    <loc>{SITE}{u}</loc>'); xml.append(f'    <lastmod>{lastmod(u)}</lastmod>')
    for hl,au in (alts or []): xml.append(f'    <xhtml:link rel="alternate" hreflang="{hl}" href="{SITE}{au}"/>')
    if u=="/": xml.append(f'    <image:image><image:loc>{SITE}/images/leke-cermjani-web-developer-kosovo.jpg</image:loc></image:image>')
    elif u in IMG: xml.append(f'    <image:image><image:loc>{IMG[u]}</image:loc></image:image>')
    xml.append('  </url>')
xml.append('</urlset>')
open(os.path.join(ROOT,"sitemap.xml"),"w").write("\n".join(xml)+"\n")

# ---- llms.txt ----
# Rebuild the "## Pages" list on every run so new or renamed pages stay listed.
llms=open(os.path.join(ROOT,"llms.txt"),encoding="utf-8").read()
pages_md="\n".join(f"- [{pg['title']}]({SITE}{pg['path']}): {pg['desc']}" for pg in services.pages+blog.posts_all)
block=f"## Pages\n- [Albanian version / Shqip]({SITE}/sq/)\n{pages_md}\n\n"
if "## Pages" in llms:
    llms=re.sub(r"## Pages\n.*?\n\n(?=## )", lambda m: block, llms, count=1, flags=re.S)
else:
    llms=llms.replace("## Contact", block+"## Contact")
open(os.path.join(ROOT,"llms.txt"),"w",encoding="utf-8").write(llms)
print("sitemap + llms done")
