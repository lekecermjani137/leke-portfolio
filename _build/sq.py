"""Builds /sq/index.html (Albanian) from the English index.html. Run before build.py changes the English nav."""
import re, json, os
from layout import ROOT, SITE, PERSON, TODAY, OGI
src = open(os.path.join(ROOT,"index.html"),encoding="utf-8").read()
h = src
def R(a,b,n=1):
    global h
    c=h.count(a); assert c==n,(a[:70],c); h=h.replace(a,b)

TITLE="Web Developer në Kosovë | Leke Cermjani, Zhvillues WordPress"
DESC="Leke Cermjani është web developer në Kosovë (Prishtinë): tema WordPress me porosi, ACF dhe dyqane WooCommerce. 5+ vite përvojë, 200+ projekte. Kërkoni ofertë."
U=SITE+"/sq/"
R('<html lang="en">','<html lang="sq">')
h=re.sub(r'<title>.*?</title>',f'<title>{TITLE}</title>',h,1)
h=re.sub(r'<meta name="description" content="[^"]*">',f'<meta name="description" content="{DESC}">',h,1)
R('<link rel="canonical" href="https://leke.dev/">',
  '<link rel="canonical" href="https://leke.dev/sq/">\n<link rel="alternate" hreflang="en" href="https://leke.dev/">\n<link rel="alternate" hreflang="sq" href="https://leke.dev/sq/">\n<link rel="alternate" hreflang="x-default" href="https://leke.dev/">')
R('<meta property="og:url" content="https://leke.dev/">','<meta property="og:url" content="https://leke.dev/sq/">')
h=re.sub(r'<meta property="og:title" content="[^"]*">','<meta property="og:title" content="Leke Cermjani | Web Developer në Kosovë">',h,1)
h=re.sub(r'<meta property="og:description" content="[^"]*">','<meta property="og:description" content="Web developer në Prishtinë, Kosovë. Tema WordPress me porosi nga Figma dhe Adobe XD, të editueshme me ACF, dhe dyqane WooCommerce.">',h,1)
R('<meta property="og:image:alt" content="Leke Cermjani, web developer in Kosovo">','<meta property="og:image:alt" content="Leke Cermjani, web developer në Kosovë">')
R('<meta property="og:locale" content="en_US">','<meta property="og:locale" content="sq_AL">\n<meta property="og:locale:alternate" content="en_US">')
h=re.sub(r'<meta name="twitter:title" content="[^"]*">','<meta name="twitter:title" content="Leke Cermjani | Web Developer në Kosovë">',h,1)
h=re.sub(r'<meta name="twitter:description" content="[^"]*">','<meta name="twitter:description" content="Zhvillim WordPress, ACF dhe WooCommerce nga Prishtina, Kosovë. 200+ projekte të përfunduara.">',h,1)

FAQ=[
("Kush është Leke Cermjani?","Leke Cermjani është web developer në Kosovë, me bazë në Prishtinë, që ndërton tema WordPress me porosi, faqe të fuqizuara me ACF dhe dyqane WooCommerce. Ka mbi 5 vite përvojë, mbi 200 projekte të përfunduara dhe që nga marsi 2022 punon në distancë si web developer në Hennessey Digital."),
("A jeni i disponueshëm si web developer në Kosovë për projekte lokale?","Po. Jam me bazë në Prishtinë dhe marr projekte WordPress për biznese dhe agjenci në Kosovë, si dhe punë në distancë për ekipe jashtë vendit. Para se të kaloja në punë në distancë në 2022, kam punuar në dy agjenci web në Prishtinë, BBROS dhe Frakton."),
("A punoni me klientë jashtë Kosovës?","Po. Pjesa më e madhe e punës sime aktuale është për ekipe në SHBA, plotësisht në distancë, me Git, Jira dhe sprinte Agile."),
("Sa kushton një faqe WordPress me porosi?","Varet nga numri i shablloneve të faqeve, nëse ju duhet WooCommerce, funksionalitete të veçanta apo veçori me AI, dhe nëse keni dizajn të gatshëm. Më dërgoni skedarin Figma ose Adobe XD, ose një përshkrim të shkurtër, dhe do t’ju kthej një ofertë fikse me afat kohor."),
("Sa kohë duhet për ndërtimin e një faqeje WordPress?","Varet nga vëllimi: një faqe e vogël prezantuese nga një dizajn i gatshëm përfundon shumë më shpejt se një faqe me shumë shabllone ose një dyqan i plotë WooCommerce. Çdo ofertë përfshin një plan të qartë me faza për ndërtimin, rishikimin dhe lansimin."),
("Pse një temë WordPress me porosi në vend të një page builder-i?","Një temë e ndërtuar nga fillimi deri në fund për faqen tuaj ngarkon vetëm kodin që i duhet faqes suaj, gjë që zakonisht do të thotë faqe më të shpejta dhe Core Web Vitals më të mira. Me ACF flexible content, ekipi juaj ka sërish një editor të lehtë, pa kodin shtesë që shtojnë page builder-at. Punoj edhe me Elementor kur klienti e preferon."),
("A mund ta përditësoj vetë faqen pas lansimit?","Po. Ndërtoj seksione të editueshme me Advanced Custom Fields, custom post types dhe opsione të temës, që ekipi juaj të shtojë faqe, të ndërrojë foto dhe të përditësojë tekste pa prekur kodin."),
("A mund ta përmirësoni shpejtësinë dhe SEO-në e faqes ekzistuese?","Po. Analizoj dhe rregulloj problemet e Core Web Vitals dhe PageSpeed, pastroj kodin e temës, shtoj schema markup dhe sigurohem që HTML-ja të jetë semantike dhe e lexueshme nga motorët e kërkimit. Mund të mirëmbaj dhe zgjeroj edhe një faqe WordPress ekzistuese."),
]
STEPS=[("Brief dhe dizajn","Më dërgoni një dizajn Figma ose Adobe XD, ose një përshkrim. E shqyrtoj, bëj pyetje dhe ju dërgoj ofertë fikse me afat kohor."),
("Ndërtimi i temës","Ndërtoj temën WordPress nga fillimi deri në fund në HTML, SCSS, JavaScript dhe PHP, të përshtatur me dizajnin në çdo madhësi ekrani."),
("Përmbajtje e editueshme","Konfiguroj fusha ACF, blloqe flexible content dhe custom post types që ekipi juaj të menaxhojë çdo seksion."),
("Shpejtësia dhe SEO","Faqet optimizohen për Core Web Vitals, me schema markup dhe HTML të pastër e semantik."),
("Testimi dhe lansimi","Testoj në shfletues dhe pajisje të ndryshme, e lansoj faqen dhe ju tregoj si ta editoni.")]

# body replacements: (old_en_text, sq_text) — each pulled from current English HTML
EN_FAQ = re.findall(r'<div class="reveal"><h3>(.*?)</h3><p>(.*?)</p></div>', h)
assert len(EN_FAQ)==len(FAQ)
for (q,a),(sq_q,sq_a) in zip(EN_FAQ,FAQ): R(f'<h3>{q}</h3><p>{a}</p>',f'<h3>{sq_q}</h3><p>{sq_a}</p>')
EN_ST = re.findall(r'<li class="reveal"><h3>(.*?)</h3><p>(.*?)</p></li>', h)
assert len(EN_ST)==len(STEPS)
for (t,d),(st,sd) in zip(EN_ST,STEPS): R(f'<h3>{t}</h3><p>{d}</p>',f'<h3>{st}</h3><p>{sd}</p>')

pairs=[
('<a class="skip" href="#main">Skip to content</a>','<a class="skip" href="#main">Kalo te përmbajtja</a>'),
('aria-label="Leke Cermjani, back to top"','aria-label="Leke Cermjani, kthehu lart"'),
('<li><a href="#about">About</a></li>','<li><a href="#about">Rreth meje</a></li>'),
('<li><a href="#services">Services</a></li>','<li><a href="#services">Shërbimet</a></li>'),
('<li><a href="#experience">Experience</a></li>','<li><a href="#experience">Përvoja</a></li>'),
('<li><a href="#skills">Skills</a></li>','<li><a href="#skills">Aftësitë</a></li>'),
('<li><a href="#work">Work</a></li>','<li><a href="#work">Punët</a></li>'),
('<li><a href="#faq">FAQ</a></li>','<li><a href="#faq">Pyetje</a></li>'),
('<li><a href="#contact">Contact</a></li>','<li><a href="#contact">Kontakt</a></li>\n        <li class="lang"><a href="/" hreflang="en" lang="en">EN</a></li>'),
('aria-label="Open menu"','aria-label="Hap menynë"'),
('<p class="role">WordPress &amp; WooCommerce, based in Pristina</p>','<p class="role">WordPress &amp; WooCommerce, me bazë në Prishtinë</p>'),
('<span class="kw">Web developer in Kosovo</span>','<span class="kw">Web developer në Kosovë</span>'),
]
for a,b in pairs: R(a,b)
h=re.sub(r'<p class="lede">.*?</p>','<p class="lede">Jam web developer në Kosovë dhe ndërtoj tema WordPress me porosi, plugin-e dhe dyqane WooCommerce, duke i kthyer dizajnet Figma dhe Adobe XD në kod të pastër e preciz që klientët e editojnë me ACF, për biznese në Kosovë dhe ekipe jashtë vendit. Mbi 200 projekte të përfunduara në më shumë se pesë vite, dhe sot AI është pjesë e shumicës së punës sime.</p>',h,1,flags=re.S)
pairs=[
('>See my work</a>','>Shiko punët e mia</a>'),
('>Email me</a>','>Më shkruaj</a>'),
('alt="Leke Cermjani, web developer in Pristina, Kosovo, in a black tuxedo and bow tie"','alt="Leke Cermjani, web developer në Prishtinë, Kosovë, me smoking të zi dhe papion"'),
('Currently at Hennessey Digital','Aktualisht në Hennessey Digital'),
('<span class="tag">About</span>','<span class="tag">Rreth meje</span>'),
('A web developer in Kosovo, faithful to the design.','Web developer në Kosovë, besnik ndaj dizajnit.'),
('I build custom WordPress themes by hand in HTML, CSS, JavaScript and PHP, and make them fully editable with Advanced Custom Fields.','Ndërtoj tema WordPress nga fillimi deri në fund në HTML, CSS, JavaScript dhe PHP, dhe i bëj plotësisht të editueshme me Advanced Custom Fields.'),
]
for a,b in pairs: R(a,b)
h=re.sub(r'<p style="margin-top:28px">Every build.*?</p>','<p style="margin-top:28px">Çdo projekt nis nga një dizajn Figma ose Adobe XD dhe përfundon si temë që klientët e përditësojnë vetë, me custom post types, fusha fleksibile ACF dhe WooCommerce kur nevojitet dyqan. AI e përdor gjatë gjithë punës, nga shkrimi dhe debug-imi i kodit deri te ndërtimi i veçorive me AI në faqet e klientëve.</p>',h,1,flags=re.S)
h=re.sub(r'<p>I started my career at web agencies in Pristina.*?</p>','<p>Karrierën e nisa në agjenci web në Prishtinë, BBROS dhe Frakton, dhe që nga 2022 punoj në distancë me ekipe në SHBA në Hennessey Digital. Sot marr projekte WordPress për biznese dhe agjenci në gjithë Kosovën dhe jashtë saj.</p>',h,1,flags=re.S)
pairs=[
('<dt>Based in</dt><dd>Pristina, Kosovo</dd>','<dt>Me bazë në</dt><dd>Prishtinë, Kosovë</dd>'),
('<dt>Experience</dt><dd>5+ years</dd>','<dt>Përvoja</dt><dd>5+ vite</dd>'),
('<dt>Projects completed</dt>','<dt>Projekte të përfunduara</dt>'),
('<dt>Currently</dt>','<dt>Aktualisht</dt>'),
('<dt>Works</dt><dd>Remote, US teams</dd>','<dt>Punon</dt><dd>Në distancë, ekipe në SHBA</dd>'),
('<dt>Specialty</dt><dd>Custom themes &amp; ACF</dd>','<dt>Specialiteti</dt><dd>Tema me porosi &amp; ACF</dd>'),
('<span class="tag">Services</span>','<span class="tag">Shërbimet</span>'),
('What I can build for you.','Çfarë mund të ndërtoj për ju.'),
('<h3>Custom WordPress theme development</h3><p>Themes coded by hand in HTML, CSS, SCSS, JavaScript and PHP, with no page-builder bloat unless you want it.</p>','<h3>Zhvillim i temave WordPress me porosi</h3><p>Tema të ndërtuara nga fillimi deri në fund në HTML, CSS, SCSS, JavaScript dhe PHP, pa kodin e tepërt të page builder-ave, përveç nëse e dëshironi.</p>'),
('<h3>Dynamic content with ACF</h3><p>Advanced Custom Fields, flexible content blocks and custom post types so your team can build and update pages without a developer.</p>','<h3>Përmbajtje dinamike me ACF</h3><p>Advanced Custom Fields, blloqe flexible content dhe custom post types që ekipi juaj të ndërtojë dhe përditësojë faqe pa developer.</p>'),
('<h3>WooCommerce development</h3><p>Online stores built from scratch, with custom product pages, cart and checkout styling that matches your brand.</p>','<h3>Zhvillim WooCommerce</h3><p>Dyqane online të ndërtuara nga zeroja, me faqe produktesh, shportë dhe checkout në stilin e brendit tuaj.</p>'),
('<h3>Figma &amp; Adobe XD to WordPress</h3><p>Pixel-perfect, responsive conversion of your designs, tested across modern browsers and screen sizes.</p>','<h3>Nga Figma &amp; Adobe XD në WordPress</h3><p>Konvertim preciz dhe responsiv i dizajneve tuaja, i testuar në shfletues modernë dhe madhësi të ndryshme ekranesh.</p>'),
('<h3>Speed &amp; technical SEO</h3><p>Core Web Vitals and PageSpeed improvements, schema markup and clean, semantic HTML that search engines can read.</p>','<h3>Shpejtësi &amp; SEO teknike</h3><p>Përmirësime të Core Web Vitals dhe PageSpeed, schema markup dhe HTML i pastër e semantik që motorët e kërkimit e lexojnë lehtë.</p>'),
('<h3>AI-powered features</h3><p>Content tools, chat widgets and workflow automation built with OpenAI and other AI APIs, integrated into your WordPress site.</p>','<h3>Veçori me AI</h3><p>Mjete për përmbajtje, chat widget-e dhe automatizim i proceseve me OpenAI dhe API të tjera AI, të integruara në faqen tuaj WordPress.</p>'),
('<span class="tag">Experience</span>','<span class="tag">Përvoja</span>'),
('Web development experience.','Përvoja në zhvillim web.'),
('Mar 2022 – Present','Mar 2022 – Sot'),
('Web Developer, remote (USA)','Web Developer, në distancë (SHBA)'),
('Sep 2021 – Apr 2022','Sht 2021 – Pri 2022'),
('Jun 2020 – Sep 2021','Qer 2020 – Sht 2021'),
('<span class="tag">Skills</span>','<span class="tag">Aftësitë</span>'),
('Web development skills and tools.','Aftësi dhe mjete të zhvillimit web.'),
('<h3>Back end</h3>','<h3>Back end</h3>'),
('<span>Custom themes</span><span>Plugins</span>','<span>Tema me porosi</span><span>Plugin-e</span>'),
('<h3>AI &amp; automation</h3>','<h3>AI &amp; automatizim</h3>'),
('<span>AI site features</span><span>Workflow automation</span>','<span>Veçori AI në faqe</span><span>Automatizim procesesh</span>'),
('<h3>Design to code</h3>','<h3>Nga dizajni në kod</h3>'),
('<span>Wireframes to code</span>','<span>Nga wireframe në kod</span>'),
('<h3>Workflow &amp; performance</h3>','<h3>Procesi &amp; performanca</h3>'),
('<span>Responsive design</span><span>Cross-browser</span>','<span>Dizajn responsiv</span><span>Cross-browser</span>'),
('<span class="tag">Selected work</span>','<span class="tag">Punë të zgjedhura</span>'),
('WordPress websites I’ve built.','Faqe WordPress që kam ndërtuar.'),
('<span id="newtab" hidden>Opens in a new tab</span>','<span id="newtab" hidden>Hapet në skedë të re</span>'),
('A selection from 200+ completed projects. Some were built during previous roles, others in my current one.','Një përzgjedhje nga mbi 200 projekte të përfunduara. Disa janë ndërtuar në punët e mëparshme, të tjerat në atë aktuale.'),
('<span class="tag">Process</span>','<span class="tag">Procesi</span>'),
('How I build a WordPress website.','Si e ndërtoj një faqe WordPress.'),
('<span class="tag">FAQ</span>','<span class="tag">Pyetje</span>'),
('Hiring a web developer in Kosovo.','Punësimi i një web developer-i në Kosovë.'),
('<span class="tag">Education</span>','<span class="tag">Edukimi</span>'),
('<h2 class="split">Education.</h2>','<h2 class="split">Edukimi.</h2>'),
('Bachelor in Computer Science and Engineering','Bachelor në Shkenca Kompjuterike dhe Inxhinieri'),
('<p>University of Business and Technology</p>','<p>Universiteti për Biznes dhe Teknologji (UBT)</p>'),
('Sep 2017 – Sep 2019','Sht 2017 – Sht 2019'),
('Have a site in mind? <em>Let’s talk.</em>','Keni një projekt në mendje? <em>Le të flasim.</em>'),
('>Send an email</a>','>Dërgo email</a>'),
('>Call +383 45 665 669</a>','>Telefono +383 45 665 669</a>'),
('<span>Web developer in Kosovo · WordPress, Pristina</span>','<span>Web developer në Kosovë · WordPress, Prishtinë</span>'),
('<nav aria-label="Footer"><a href="#services">Services</a><a href="#work">Work</a><a href="#faq">FAQ</a><a href="#contact">Contact</a></nav>',
 '<nav aria-label="Footer"><a href="#services">Shërbimet</a><a href="#work">Punët</a><a href="#faq">Pyetje</a><a href="#contact">Kontakt</a><a href="/" hreflang="en">English</a></nav>'),
]
for a,b in pairs: R(a,b)
R(', custom theme</span>',', temë me porosi</span>',5)
R('WordPress with Elementor</span>','WordPress me Elementor</span>')
# Experience bullets
exp_sq=[
"<strong>AI në shumicën e projekteve.</strong> AI është pjesë e pothuajse çdo detyre në ekip: shkrimi dhe rishikimi i kodit me GitHub Copilot, Claude dhe ChatGPT, debug më i shpejtë, prototipe të veçorive të reja dhe automatizimi i proceseve të brendshme.",
"Ndërtoj veçori me AI për faqet, si mjete për përmbajtje dhe chat widget-e, me OpenAI dhe API të tjera AI.",
"Ndërtoj tema dhe plugin-e WordPress me porosi në PHP, HTML, SCSS dhe JavaScript, duke i kthyer dizajnet Figma dhe Adobe XD në kod preciz që funksionon në të gjithë shfletuesit.",
"I bëj faqet dinamike me ACF: blloqe flexible content të ripërdorshme, opsione të temës dhe custom post types që u lejojnë ekipeve të përmbajtjes të ndërtojnë faqe të reja vetë.",
"Zhvilloj funksionalitete WooCommerce për platforma multi-site të klientëve.",
"Optimizoj performancën për Core Web Vitals dhe implementoj schema markup si pjesë e punës më të gjerë për SEO teknike.",
"Mirëmbaj dhe zgjeroj faqe ekzistuese të klientëve, në bashkëpunim me dizajnerë, specialistë SEO dhe menaxherë projektesh në një proces Agile me Git.",
"Ndërtova dhe mirëmbajta faqe WooCommerce me porosi nga zeroja me PHP, ACF dhe Elementor.",
"Menaxhova arkitekturën backend të WordPress, përfshirë custom post types, opsionet e temës dhe konfigurimin e plugin-eve.",
"Ktheva dizajne në layout-e responsive për të gjithë shfletuesit dhe konfigurova seksione të editueshme me ACF.",
"Përfundova mbi 10 projekte në afat brenda një ekipi Scrum, me standarde të larta të rishikimit të kodit dhe pa asnjë gabim kritik në prodhim.",
"Ndoqa detyrat dhe sprintet në Jira dhe punova ngushtë me dizajnerë e menaxherë projektesh nga fillimi deri te lansimi.",
"Zhvillova dhe mirëmbajta faqe WordPress me tema me porosi dhe Elementor, duke balancuar fleksibilitetin e dizajnit me kod efikas.",
"Ndërtova veçori interaktive të ndërfaqes me JavaScript dhe jQuery për të rritur angazhimin e përdoruesve.",
"Konvertova dizajne PSD dhe Adobe XD në HTML dhe CSS responsiv, e pastaj në tema WordPress.",
"Propozova dhe realizova veçori të reja në mënyrë të pavarur dhe udhëhoqa projekte nga planifikimi deri te dorëzimi.",
"Kujdesesha për përditësime, rregullime dhe mirëmbajtje të vazhdueshme të faqeve live të klientëve.",
]
seg_start=h.index('<!-- EXPERIENCE -->'); seg_end=h.index('<!-- SKILLS -->')
seg=h[seg_start:seg_end]
items=re.findall(r'<li>(.*?)</li>',seg); assert len(items)==len(exp_sq),len(items)
for en,sq in zip(items,exp_sq): seg=seg.replace(f'<li>{en}</li>',f'<li>{sq}</li>',1)
seg=seg.replace('aria-label="Main tools"','aria-label="Mjetet kryesore"').replace('Web Developer, Pristina','Web Developer, Prishtinë')
h=h[:seg_start]+seg+h[seg_end:]

# schema (Albanian page references the same Person entity)
graph={"@context":"https://schema.org","@graph":[
 {"@type":"ProfilePage","@id":U+"#profilepage","url":U,"name":TITLE,"description":DESC,"inLanguage":"sq",
  "isPartOf":{"@id":SITE+"/#website"},"mainEntity":{"@id":PERSON},"primaryImageOfPage":{"@id":SITE+"/#portrait"},"dateModified":TODAY},
 {"@type":"Person","@id":PERSON,"name":"Leke Cermjani","url":SITE+"/","jobTitle":"Web Developer"},
 {"@type":"HowTo","@id":U+"#process","name":"Si e ndërton Leke Cermjani një faqe WordPress me porosi","inLanguage":"sq",
  "step":[{"@type":"HowToStep","position":i+1,"name":t,"text":d} for i,(t,d) in enumerate(STEPS)]},
 {"@type":"FAQPage","@id":U+"#faq","inLanguage":"sq","isPartOf":{"@id":U+"#profilepage"},
  "mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]},
]}
h=re.sub(r'<script type="application/ld\+json">.*?</script>',lambda m:'<script type="application/ld+json">\n'+json.dumps(graph,ensure_ascii=False,indent=1)+'\n</script>',h,1,flags=re.S)
os.makedirs(os.path.join(ROOT,"sq"),exist_ok=True)
open(os.path.join(ROOT,"sq/index.html"),"w",encoding="utf-8").write(h)
print("sq written")
