"""One-off edits to the English homepage: links to new pages, hreflang, nav."""
import os,re
from layout import ROOT
F=os.path.join(ROOT,"index.html"); h=open(F,encoding="utf-8").read()
def R(a,b,n=1):
    global h
    if b in h and a not in h: return
    c=h.count(a); assert c==n,(a[:70],c); h=h.replace(a,b)
R('<link rel="canonical" href="https://leke.dev/">','<link rel="canonical" href="https://leke.dev/">\n<link rel="alternate" hreflang="en" href="https://leke.dev/">\n<link rel="alternate" hreflang="sq" href="https://leke.dev/sq/">\n<link rel="alternate" hreflang="x-default" href="https://leke.dev/">')
R('<meta property="og:locale" content="en_US">','<meta property="og:locale" content="en_US">\n<meta property="og:locale:alternate" content="sq_AL">')
R('<li><a href="#faq">FAQ</a></li>','<li><a href="#faq">FAQ</a></li>\n        <li><a href="/blog/">Blog</a></li>')
R('<li><a href="#contact">Contact</a></li>\n','<li><a href="#contact">Contact</a></li>\n        <li class="lang"><a href="/sq/" hreflang="sq" lang="sq" aria-label="Shqip">SQ</a></li>\n')
R('<h3>Custom WordPress theme development</h3>','<h3><a href="/services/custom-wordpress-theme-development/">Custom WordPress theme development</a></h3>')
R('<h3>WooCommerce development</h3>','<h3><a href="/services/woocommerce-development/">WooCommerce development</a></h3>')
R('<h3>Figma &amp; Adobe XD to WordPress</h3>','<h3><a href="/services/figma-to-wordpress/">Figma &amp; Adobe XD to WordPress</a></h3>')
R('Today I take on WordPress projects for businesses and agencies across Kosovo and abroad.</p>',
  'Today I take on <a href="/wordpress-developer-kosovo/">WordPress projects for businesses and agencies across Kosovo</a> and abroad.</p>')
R('<nav aria-label="Footer"><a href="#services">Services</a><a href="#work">Work</a><a href="#faq">FAQ</a><a href="#contact">Contact</a></nav>',
  '<nav aria-label="Footer"><a href="/services/">Services</a><a href="/wordpress-developer-kosovo/">WordPress developer Kosovo</a><a href="/blog/">Blog</a><a href="#faq">FAQ</a><a href="/sq/" hreflang="sq">Shqip</a></nav>')
# services section: link to all services
R('''      </ul>
    </div>
  </section>

  <!-- EXPERIENCE -->''','''      </ul>
      <p class="note"><a href="/services/" style="color:var(--gold)">All WordPress development services</a> · <a href="/wordpress-developer-kosovo/" style="color:var(--gold)">Hire a WordPress developer in Kosovo</a></p>
    </div>
  </section>

  <!-- EXPERIENCE -->''')
# styles for links inside headings + lang pill
if '.svc-list h3 a' not in h:
    i=h.index('/* ---------- seo additions ---------- */')
    h=h[:i]+'''.svc-list h3 a{color:inherit;text-decoration:none;background:linear-gradient(var(--gold),var(--gold)) 0 100%/0 1px no-repeat;transition:background-size .4s var(--ease)}
.svc-list h3 a:hover{background-size:100% 1px}
.about-body p a{color:#7a5f17;text-underline-offset:3px}
.lang a{border:1px solid rgba(201,168,76,.5);border-radius:999px;padding:3px 10px !important;font-size:13px !important}
.lang a::after{display:none}
'''+h[i:]
# testimonials placeholder (kept as an HTML comment until real quotes are added)
if 'TESTIMONIALS' not in h:
    R('\n  <!-- PROCESS -->','''
  <!-- TESTIMONIALS: add only real quotes, with the person's permission, then remove the comment markers.
  <section class="sec light" id="testimonials">
    <div class="wrap">
      <div class="sec-head"><span class="tag">Testimonials</span><h2 class="split">What people say.</h2></div>
      <ul class="steps">
        <li class="reveal"><blockquote><p>“QUOTE TEXT”</p></blockquote><p><strong>NAME</strong>, ROLE at COMPANY</p></li>
      </ul>
    </div>
  </section>
  -->

  <!-- PROCESS -->''')
open(F,"w",encoding="utf-8").write(h); print("home updated")
