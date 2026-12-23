"""Albanian subpages under /sq/ (the Albanian homepage itself is edited by hand in /sq/index.html)."""
from layout import *

PUB, PUB_LABEL = "2026-12-23", "23 dhjetor 2026"
AUTHOR = '''<div class="author"><img src="/images/leke-cermjani-web-developer-kosovo.webp" alt="Leke Cermjani" width="64" height="64" loading="lazy"><p><strong>Leke Cermjani</strong> është web developer në Prishtinë. Që nga viti 2020 ndërton tema WordPress me porosi, faqe me ACF dhe dyqane WooCommerce. <a href="/sq/">Më shumë për Leken</a></p></div>'''
pages=[]

p="/sq/sa-kushton-nje-faqe-interneti-ne-kosove/"
title="Sa kushton një faqe interneti në Kosovë? | Leke Cermjani"
desc="Sa kushton krijimi i një faqeje interneti në Kosovë: faqe e thjeshtë nga rreth 200 €, WordPress nga rreth 500 €, dyqan online nga rreth 1.000 €."
TIERS=[("Faqe e thjeshtë",200),("Faqe biznesi me WordPress",500),("Dyqan online me WooCommerce",1000)]
faq=[("Sa kushton një faqe e thjeshtë interneti?","Te unë, një faqe e thjeshtë prezantuese fillon nga rreth 200 €. Çmimi rritet kur duhen më shumë faqe, dizajn i veçantë ose funksione shtesë."),
("Sa kushton një dyqan online në Kosovë?","Një dyqan online me WooCommerce fillon nga rreth 1.000 €. Çmimin e ndryshojnë sidomos numri i produkteve, variantet, mënyrat e pagesës dhe rregullat e dërgesës."),
("A përfshihen domaini dhe hostingu në çmim?","Domaini dhe hostingu janë kosto që përsëriten dhe zakonisht i paguhen ofruesit, jo developerit. Në ofertë shkruhet qartë çfarë përfshihet dhe çfarë paguani veç."),
("Pse ofertat për të njëjtën faqe ndryshojnë kaq shumë?","Sepse shpesh nuk ofrojnë të njëjtën punë. Njëra mund të jetë shabllon i gatshëm, tjetra dizajn dhe kod i bërë për ju. Krahasoni çfarë përfshihet, jo vetëm shumën."),
("A mund ta ndryshoj vetë përmbajtjen më pas?","Po, nëse faqja ndërtohet me një sistem si WordPress. Tekstet, fotot dhe produktet i ndryshoni nga paneli, pa prekur kodin.")]
rows="".join(f'<tr><td>{n}</td><td><strong>nga rreth {f"{v:,}".replace(",",".")} €</strong></td><td>{w}</td></tr>\n' for (n,v),w in zip(TIERS,[
 "Biznese të vogla që duan të jenë online me informatat kryesore dhe kontaktin",
 "Kompani që duan disa faqe, shërbime, blog dhe përmbajtje që e ndryshojnë vetë",
 "Dyqane që duan të shesin online, me shportë, porosi dhe menaxhim produktesh"]))
TOC=[("cmimet","Çmimet"),("ndikon","Çfarë e ndryshon çmimin"),("tjera","Kostot e tjera"),("zgjedh","Cila ju duhet"),("oferta","Si të krahasoni ofertat"),("kursim","Si të kurseni"),("faq","Pyetje")]
inner=f'''<p class="answer">Një faqe e thjeshtë interneti në Kosovë fillon te unë nga rreth 200 €, një faqe biznesi me WordPress nga rreth 500 € dhe një dyqan online nga rreth 1.000 €. Çmimi final varet nga numri i faqeve, dizajni dhe funksionet që ju duhen.</p>
<h2 id="cmimet">Çmimet sipas llojit të faqes</h2>
<p>Këto janë çmimet e mia fillestare. Shërbejnë për të planifikuar buxhetin, ndërsa shuma e saktë jepet në ofertë, pasi të kuptoj çfarë ju duhet.</p>
<table>
<thead><tr><th scope="col">Lloji</th><th scope="col">Çmimi</th><th scope="col">Për kë është</th></tr></thead>
<tbody>
{rows}</tbody>
</table>
<p>Developerë dhe agjenci të tjera kanë çmime të tjera, prandaj kërkoni disa oferta para se të vendosni.</p>
<h2 id="ndikon">Çfarë e ndryshon çmimin</h2>
<ul>
<li><strong>Numri i shablloneve.</strong> Dhjetë faqe me të njëjtën pamje kërkojnë më pak punë se pesë faqe krejt të ndryshme.</li>
<li><strong>Dizajni.</strong> Nëse keni një dizajn të gatshëm në Figma ose Adobe XD, puna nis menjëherë nga kodi. Nëse jo, duhet kohë edhe për dizajnin.</li>
<li><strong>Funksionet.</strong> Rezervimet, pagesat, filtrat, llogaritë e klientëve dhe lidhjet me sisteme të tjera shtojnë punë.</li>
<li><strong>Gjuhët.</strong> Një faqe shqip, anglisht dhe gjermanisht kërkon përkthim, konfigurim dhe testim për secilën gjuhë.</li>
<li><strong>Përmbajtja.</strong> Tekstet dhe fotot e gatshme e shkurtojnë projektin. Shkrimi dhe fotografimi janë punë më vete.</li>
<li><strong>Migrimi.</strong> Nëse keni faqe të vjetër, duhet kohë për të bartur përmbajtjen dhe për të ruajtur adresat që njeh Google.</li>
</ul>
<h2 id="tjera">Kostot përtej ndërtimit</h2>
<p>Ndërtimi paguhet një herë, por një faqe ka edhe kosto të vazhdueshme. Pyesni për to që në fillim:</p>
<ul>
<li><strong>Domaini:</strong> adresa e faqes, që rinovohet zakonisht çdo vit.</li>
<li><strong>Hostingu:</strong> serveri ku qëndron faqja, me pagesë mujore ose vjetore.</li>
<li><strong>Licencat:</strong> WordPress dhe WooCommerce janë falas, por disa plugin-e, si ACF Pro, kanë licencë me pagesë.</li>
<li><strong>Mirëmbajtja:</strong> përditësimet, kopjet rezervë dhe ndryshimet e vogla pas lansimit.</li>
</ul>
<h2 id="zgjedh">Cila faqe ju duhet?</h2>
<h3>Faqe e thjeshtë</h3>
<p>Mjafton kur klientët duhet vetëm të kuptojnë çfarë bëni, ku jeni dhe si t'ju kontaktojnë. Është zgjedhje e mirë për një zanatli, një lokal ose një biznes që sapo ka nisur.</p>
<h3>Faqe biznesi me WordPress</h3>
<p>Zgjidheni kur keni disa shërbime, doni faqe të veçantë për secilin ose planifikoni të shkruani blog. Ekipi juaj e ndryshon përmbajtjen vetë, pa pritur developerin.</p>
<h3>Dyqan online</h3>
<p>Një <a href="/sq/dyqan-online/">dyqan online</a> ju duhet kur klientët do të porosisin drejtpërdrejt në faqe. Përpara se të nisni, mendoni për produktet, dërgesën, kthimet dhe mënyrat e pagesës, sepse këto përcaktojnë pjesën më të madhe të punës.</p>
<h2 id="oferta">Si t'i krahasoni ofertat</h2>
<p>Dy oferta me çmime të ndryshme mund të jenë për punë krejt të ndryshme. Bëni këto pyetje para se të nënshkruani:</p>
<ol>
<li>Sa faqe dhe sa raunde ndryshimesh përfshihen?</li>
<li>A është dizajni i bërë për mua apo shabllon i gatshëm?</li>
<li>Kush e ka pronësinë e domainit, hostingut dhe kodit?</li>
<li>A do të mund ta ndryshoj vetë përmbajtjen?</li>
<li>A testohet faqja në telefon dhe a kontrollohet shpejtësia?</li>
<li>Çfarë ndodh nëse diçka prishet pas lansimit?</li>
</ol>
<p>Pronësia ka shumë rëndësi. Domaini duhet të jetë i regjistruar në emrin tuaj, që të mos vareni nga askush nëse ndërroni developer.</p>
<h2 id="kursim">Si të kurseni pa e dëmtuar faqen</h2>
<ul>
<li>Përgatitni tekstet, logon dhe fotot para se të nisë puna.</li>
<li>Filloni me faqet që ju sjellin klientë dhe shtoni të tjerat më vonë.</li>
<li>Tregoni dy ose tri faqe që ju pëlqejnë dhe shpjegoni pse.</li>
<li>Mblidhni komentet nga ekipi dhe dërgojini bashkë, jo një nga një.</li>
</ul>
<p>Doni një shumë të saktë? <a href="mailto:lekecermjani@gmail.com">Më shkruani me pak fjalë çfarë ju duhet</a> dhe ju kthej ofertë me çmim fiks dhe afat. Mund të shihni edhe <a href="/sq/#work">punët e mia</a> dhe shërbimet: <a href="/sq/krijimi-i-faqeve-te-internetit/">krijimi i faqeve të internetit</a>, <a href="/sq/zhvillues-wordpress-kosove/">zhvillim WordPress</a> dhe <a href="/sq/dyqan-online/">dyqan online</a>.</p>
<h2 id="faq">Pyetje të shpeshta</h2>
{faq_html(faq)}
{AUTHOR}'''
toc='<nav class="toc" aria-label="Në këtë faqe"><b>Në këtë faqe</b><ol>'+''.join(f'<li><a href="#{i}">{t}</a></li>' for i,t in TOC)+'</ol></nav>'
u=SITE+p
pages.append(dict(path=p,title=title,desc=desc,lang="sq",eyebrow="Udhëzues",h1="Sa kushton një faqe interneti në Kosovë?",
  lede="Çmime fillestare, çfarë i ndryshon ato dhe si të krahasoni ofertat para se të vendosni.",
  body=f'\n  <section class="sec light">\n    <div class="wrap layout">\n      {toc}\n      <article class="prose">\n{inner}\n      </article>\n    </div>\n  </section>',
  crumbs=[("/sq/","Kryefaqja"),(p,"Sa kushton një faqe interneti")],
  og_type="article",
  meta_line=f'Nga <a href="/sq/" style="color:inherit">Leke Cermjani</a> · Publikuar më <time datetime="{PUB}">{PUB_LABEL}</time>',
  image_alt="Çmimet fillestare: faqe e thjeshtë nga rreth 200 euro, faqe WordPress nga rreth 500 euro, dyqan online nga rreth 1000 euro",
  ld_nodes=[{"@type":"BlogPosting","@id":u+"#article","mainEntityOfPage":u,"url":u,"headline":"Sa kushton një faqe interneti në Kosovë?","description":desc,
      "image":{"@type":"ImageObject","url":img_url(p),"width":1200,"height":630},"datePublished":PUB,"dateModified":PUB,"inLanguage":"sq",
      "author":{"@id":PERSON},"publisher":{"@id":PERSON},"isPartOf":{"@id":SITE+"/#website"},"about":{"@id":u+"#service"}},
    {"@type":"Service","@id":u+"#service","name":"Krijimi i faqeve të internetit","serviceType":"Krijimi i faqeve të internetit","url":u,"provider":{"@id":PERSON},
      "areaServed":{"@type":"Country","name":"Kosovo"},
      "offers":[{"@type":"Offer","name":n,"priceSpecification":{"@type":"PriceSpecification","minPrice":v,"priceCurrency":"EUR"}} for n,v in TIERS]},
    faq_ld(u,faq)]))


# ---------- service pages in Albanian ----------
PRICING="/sq/sa-kushton-nje-faqe-interneti-ne-kosove/"
P_WEB, P_WP, P_SHOP = "/sq/krijimi-i-faqeve-te-internetit/", "/sq/zhvillues-wordpress-kosove/", "/sq/dyqan-online/"
SQ_CARDS={
 P_WEB:("Shërbim","Krijimi i faqeve të internetit","Faqe të shpejta për biznese, nga faqja e thjeshtë prezantuese te faqja me shumë shërbime."),
 P_WP:("Shërbim","Zhvillues WordPress në Kosovë","Tema WordPress me porosi, që ekipi juaj i ndryshon vetë."),
 P_SHOP:("Shërbim","Dyqan online me WooCommerce","Dyqane me produkte, shportë dhe porosi, në stilin e brendit tuaj."),
 PRICING:("Udhëzues","Sa kushton një faqe interneti në Kosovë?","Çmimet fillestare dhe çfarë i ndryshon ato."),
}

def sq_service(path, title, desc, h1, lede, crumb, inner, faq, name, price, image_alt, alternates=None):
    u=SITE+path
    cards="\n".join(f'<li><a href="{x}"><span class="kicker">{k}</span><h3>{t}</h3><p>{d}</p></a></li>' for x,(k,t,d) in SQ_CARDS.items() if x!=path)
    body=f'''
  <section class="sec light">
    <div class="wrap layout">
      <div></div>
      <div class="prose">
{inner}
<h2 id="faq">Pyetje të shpeshta</h2>
{faq_html(faq)}
{AUTHOR}
      </div>
    </div>
  </section>
  <section class="sec services">
    <div class="wrap">
      <div class="sec-head"><span class="tag">Më shumë</span><h2>Shërbime dhe çmime.</h2></div>
      <ul class="cards">
{cards}
      </ul>
    </div>
  </section>'''
    pages.append(dict(path=path,title=title,desc=desc,lang="sq",eyebrow="Shërbim",h1=h1,lede=lede,body=body,
      crumbs=[("/sq/","Kryefaqja"),(path,crumb)],image_alt=image_alt,alternates=alternates,
      ld_nodes=[{"@type":"WebPage","@id":u+"#webpage","url":u,"name":name,"description":desc,"inLanguage":"sq","isPartOf":{"@id":SITE+"/#website"},
          "about":{"@id":u+"#service"},"primaryImageOfPage":img_url(path),"datePublished":PUB,"dateModified":PUB},
        {"@type":"Service","@id":u+"#service","name":name,"serviceType":name,"description":desc,"url":u,"provider":{"@id":PERSON},
          "areaServed":{"@type":"Country","name":"Kosovo"},
          "offers":{"@type":"Offer","priceSpecification":{"@type":"PriceSpecification","minPrice":price,"priceCurrency":"EUR"}}},
        faq_ld(u,faq)]))

# 1. Websites
sq_service(P_WEB,"Krijimi i faqeve të internetit në Kosovë | Leke Cermjani",
 "Krijimi i faqeve të internetit për biznese në Kosovë: faqe e thjeshtë nga rreth 200 €, WordPress nga rreth 500 €. Dizajn për telefon dhe ofertë me çmim fiks.",
 "Krijimi i faqeve të internetit.","Faqe të shpejta dhe të qarta për biznese në Kosovë, të ndërtuara nga një developer në Prishtinë.","Krijimi i faqeve të internetit",
 f'''<p class="answer">Krijoj faqe interneti për biznese në Kosovë, nga faqja e thjeshtë prezantuese te faqja e plotë me WordPress. Një faqe e thjeshtë fillon nga rreth 200 €, ndërsa një faqe biznesi me WordPress nga rreth 500 €. Para se të nisë puna, merrni ofertë me çmim fiks dhe afat.</p>
<h2 id="cfare">Çfarë përfshin puna</h2>
<ul>
<li><strong>Dizajn që përshtatet me çdo ekran.</strong> Faqja kontrollohet në telefon, tablet dhe kompjuter.</li>
<li><strong>Kod i pastër dhe i shpejtë.</strong> Fotot kompresohen dhe Core Web Vitals kontrollohen para lansimit.</li>
<li><strong>Bazat e SEO-së.</strong> Tituj, përshkrime, strukturë e rregullt e përmbajtjes dhe schema markup.</li>
<li><strong>Kontakt i lehtë.</strong> Telefoni, emaili, harta ose formulari, sipas mënyrës si ju kontaktojnë klientët.</li>
<li><strong>Dorëzim i plotë.</strong> Qasja, kodi dhe faqja mbeten tuajat.</li>
</ul>
<h2 id="llojet">Cilën faqe ju duhet?</h2>
<table>
<thead><tr><th scope="col">Lloji</th><th scope="col">Kur ju përshtatet</th><th scope="col">Çmimi</th></tr></thead>
<tbody>
<tr><td>Faqe e thjeshtë</td><td>Doni të tregoni çfarë bëni, ku jeni dhe si t'ju kontaktojnë</td><td>nga rreth 200 €</td></tr>
<tr><td><a href="{P_WP}">Faqe me WordPress</a></td><td>Keni disa shërbime, doni blog ose doni ta ndryshoni vetë përmbajtjen</td><td>nga rreth 500 €</td></tr>
<tr><td><a href="{P_SHOP}">Dyqan online</a></td><td>Klientët do të porosisin drejtpërdrejt në faqe</td><td>nga rreth 1.000 €</td></tr>
</tbody>
</table>
<p>Çfarë e rrit ose e ul çmimin shpjegohet te udhëzuesi <a href="{PRICING}">sa kushton një faqe interneti në Kosovë</a>.</p>
<h2 id="procesi">Si punojmë bashkë</h2>
<ol>
<li><strong>Më shkruani.</strong> Mjaftojnë pak fjalë për biznesin, faqet që ju duhen dhe afatin.</li>
<li><strong>Merrni ofertën.</strong> Bëj pyetjet që duhen dhe ju dërgoj çmim fiks me afat.</li>
<li><strong>Ndërtimi.</strong> E shihni faqen në një link prove dhe jepni komente para lansimit.</li>
<li><strong>Lansimi.</strong> E vendos faqen në domainin tuaj dhe ju tregoj si ta përdorni.</li>
</ol>
<h2 id="pergatitja">Çfarë të përgatitni</h2>
<ul>
<li>Logon dhe ngjyrat, nëse i keni.</li>
<li>Një përshkrim të shkurtër për secilin shërbim.</li>
<li>Foto të vërteta të punës, lokalit ose ekipit.</li>
<li>Dy ose tri faqe që ju pëlqejnë, me arsyen pse.</li>
</ul>
<p>Nuk keni gjithçka gati? Mund ta nisim bisedën edhe pa to. Shihni ndërkohë <a href="/sq/#work">disa nga punët e mia</a>.</p>''',
 [("Sa kushton krijimi i një faqeje interneti?","Te unë, një faqe e thjeshtë fillon nga rreth 200 €, një faqe biznesi me WordPress nga rreth 500 € dhe një dyqan online nga rreth 1.000 €. Shuma e saktë jepet në ofertë."),
  ("Sa zgjat krijimi i një faqeje?","Varet nga numri i faqeve, funksionet dhe sa shpejt vijnë tekstet, fotot dhe komentet. Afatin e shkruaj në ofertë, bashkë me çmimin."),
  ("A do të duket mirë faqja në telefon?","Po. Çdo faqe ndërtohet që të përshtatet me ekranin dhe kontrollohet në telefon, tablet dhe kompjuter para lansimit."),
  ("A më duhet domain dhe hosting?","Po, faqja ka nevojë për të dyja. Nëse nuk i keni, ju ndihmoj t'i zgjidhni dhe t'i regjistroni në emrin tuaj."),
  ("A punoni vetëm me biznese në Prishtinë?","Jo. Jam në Prishtinë, por punoj me biznese nga e gjithë Kosova. Shumica e projekteve kryhen online.")],
 "Krijimi i faqeve të internetit",200,"Hapat e krijimit të një faqeje interneti: biseda, oferta, ndërtimi, prova dhe lansimi")

# 2. WordPress
sq_service(P_WP,"Zhvillues WordPress në Kosovë | Leke Cermjani, Prishtinë",
 "Zhvillues WordPress në Prishtinë: tema me porosi nga Figma ose Adobe XD, përmbajtje që e ndryshoni vetë me ACF, shpejtësi dhe SEO teknike. Nga rreth 500 €.",
 "Zhvillues WordPress në Kosovë.","Tema WordPress me porosi, të shpejta dhe të lehta për t'u ndryshuar nga ekipi juaj.","Zhvillues WordPress në Kosovë",
 f'''<p class="answer">Jam Leke Cermjani, zhvillues WordPress në Prishtinë. Ndërtoj tema me porosi nga dizajne në Figma ose Adobe XD dhe i bëj të editueshme me Advanced Custom Fields (ACF), që ekipi juaj t'i ndryshojë faqet pa prekur kodin. Një faqe biznesi me WordPress fillon nga rreth 500 €.</p>
<h2 id="cfare">Çfarë ndërtoj me WordPress</h2>
<ul>
<li><strong>Tema me porosi:</strong> kod i shkruar për faqen tuaj, pa shabllon të gatshëm.</li>
<li><strong>Nga Figma ose Adobe XD në WordPress:</strong> dizajni juaj bëhet faqe që punon në çdo ekran.</li>
<li><strong>Përmbajtje e editueshme me ACF:</strong> seksione që i shtoni, i ndryshoni dhe i renditni vetë.</li>
<li><strong><a href="{P_SHOP}">Dyqane me WooCommerce</a>:</strong> faqe produktesh, shportë dhe porosi në stilin e brendit.</li>
<li><strong>Shpejtësi dhe SEO teknike:</strong> Core Web Vitals, schema markup dhe HTML semantik.</li>
<li><strong>Rregullime në faqe ekzistuese:</strong> gabime, ngadalësi ose funksione të reja.</li>
</ul>
<h2 id="tema">Temë me porosi apo shabllon i gatshëm?</h2>
<table>
<thead><tr><th scope="col">Pyetja</th><th scope="col">Temë me porosi</th><th scope="col">Shabllon ose page builder</th></tr></thead>
<tbody>
<tr><td>Dizajni</td><td>I bërë për brendin tuaj</td><td>I përshtatur nga një model i gatshëm</td></tr>
<tr><td>Kodi</td><td>Vetëm ajo që i duhet faqes</td><td>Zakonisht më shumë kod dhe plugin-e</td></tr>
<tr><td>Editimi</td><td>Fusha të qarta, dizajni nuk prishet lehtë</td><td>Liri e plotë, por më e lehtë të prishet pamja</td></tr>
<tr><td>Kostoja fillestare</td><td>Më e lartë</td><td>Më e ulët për faqe të thjeshta</td></tr>
</tbody>
</table>
<p>Për faqe të vogla, një shabllon mund të mjaftojë, dhe ua them hapur kur është kështu. Kur klienti e preferon, punoj edhe me Elementor. Krahasimi i plotë, në anglisht: <a href="/blog/custom-wordpress-theme-vs-page-builder/" hreflang="en">temë me porosi apo page builder</a>.</p>
<h2 id="pervoja">Përvoja</h2>
<p>Punoj si web developer nga qershori 2020: fillimisht te BBROS dhe Frakton në Prishtinë, dhe që nga marsi 2022 në distancë për Hennessey Digital, agjenci në SHBA. Kam diplomë bachelor në Shkenca Kompjuterike dhe Inxhinieri nga UBT. Shihni <a href="/sq/#work">punët</a> dhe <a href="/sq/#experience">përvojën e plotë</a>.</p>
<h2 id="procesi">Si shkon projekti</h2>
<ol>
<li><strong>Dizajni ose përshkrimi.</strong> Dërgoni skedarin e dizajnit ose shkruani çfarë ju duhet.</li>
<li><strong>Oferta.</strong> Merrni çmim fiks, afat dhe listën e asaj që përfshihet.</li>
<li><strong>Zhvillimi.</strong> Ndërtoj temën dhe fushat, dhe ju tregoj faqen në një link prove.</li>
<li><strong>Lansimi dhe trajnimi.</strong> Kontrolloj shpejtësinë dhe SEO-në, pastaj ju tregoj si ta ndryshoni përmbajtjen.</li>
</ol>
<h2 id="mirembajtja">Pas lansimit</h2>
<p>WordPress kërkon përditësime të rregullta, kopje rezervë dhe kontroll që formularët punojnë. Merremi vesh që në fillim kush kujdeset për to: ju, hostingu apo unë. Kodi dhe qasja mbeten tuajat në çdo rast.</p>''',
 [("Sa kushton një faqe me WordPress?",f'Një faqe biznesi me WordPress fillon te unë nga rreth 500 €. Çmimin e ndryshojnë numri i shablloneve, dizajni, gjuhët dhe funksionet shtesë. Më shumë te <a href="{PRICING}">udhëzuesi i çmimeve</a>.'),
  ("A mund ta ndryshoj vetë faqen?","Po. Tekstet, fotot dhe seksionet i ndryshoni nga paneli i WordPress-it, në fusha të emërtuara qartë. Në fund të projektit ju tregoj si bëhet."),
  ("A e rregulloni një faqe WordPress që është e ngadaltë?","Po. Së pari e mas faqen për të gjetur shkakun, si foto të mëdha, plugin-e të rënda ose hosting të dobët. Pastaj ju dërgoj ofertë për rregullimin."),
  ("A punoni me dizajnin e dikujt tjetër?","Po. Punoj nga skedarë Figma, Adobe XD dhe Photoshop dhe mund të bashkëpunoj drejtpërdrejt me dizajnerin tuaj."),
  ("Kujt i takon kodi?","Juve. Tema ndërtohet për projektin tuaj dhe dorëzohet bashkë me faqen, me qasje të plotë.")],
 "Zhvillim WordPress",500,"Çfarë përfshin zhvillimi WordPress: temë me porosi, ACF, WooCommerce, shpejtësi dhe SEO teknike",
 alternates=[("en","/wordpress-developer-kosovo/"),("sq",P_WP)])

# 3. Online store
sq_service(P_SHOP,"Krijimi i dyqanit online në Kosovë | WooCommerce, Leke",
 "Krijimi i dyqanit online me WooCommerce në Kosovë, nga rreth 1.000 €: faqe produktesh, shportë, porosi dhe dërgesë, në stilin e brendit tuaj. Kërkoni ofertë.",
 "Dyqan online me WooCommerce.","Dyqane që i menaxhoni vetë, me produkte, shportë dhe porosi në stilin e brendit tuaj.","Dyqan online",
 f'''<p class="answer">Ndërtoj dyqane online me WooCommerce, sistemi i shitjes për WordPress. Klienti e gjen produktin, e shton në shportë dhe porosit, ndërsa ju i menaxhoni produktet dhe porositë nga një panel. Një dyqan online fillon te unë nga rreth 1.000 €.</p>
<h2 id="cfare">Çfarë përfshin një dyqan</h2>
<ul>
<li><strong>Katalogu:</strong> kategori, filtra, variante si madhësia dhe ngjyra, dhe gjendja në stok.</li>
<li><strong>Faqja e produktit:</strong> foto, përshkrim, çmim dhe produkte të ngjashme.</li>
<li><strong>Shporta dhe porosia:</strong> hapa të shkurtër, me vetëm fushat që duhen.</li>
<li><strong>Dërgesa dhe pagesa:</strong> zonat, tarifat dhe mënyrat e pagesës që zgjidhni.</li>
<li><strong>Emailat e porosive:</strong> njoftime automatike për ju dhe për klientin.</li>
</ul>
<h2 id="vendosni">Çfarë të vendosni para se të nisni</h2>
<table>
<thead><tr><th scope="col">Vendimi</th><th scope="col">Pse ka rëndësi</th></tr></thead>
<tbody>
<tr><td>Sa produkte dhe variante keni</td><td>Përcakton strukturën e katalogut dhe kohën për futjen e tyre</td></tr>
<tr><td>Si paguajnë klientët</td><td>Pagesa në dorëzim është e thjeshtë; kartela kërkon marrëveshje me bankën ose ofruesin e pagesave</td></tr>
<tr><td>Ku dërgoni</td><td>Tarifat mund të ndryshojnë për Kosovën, Shqipërinë dhe vendet tjera</td></tr>
<tr><td>Si bëhen kthimet</td><td>Rregullat duhet të jenë të shkruara qartë para porosisë së parë</td></tr>
<tr><td>Kush i përpunon porositë</td><td>Dikush duhet t'i shohë porositë dhe ta përditësojë stokun çdo ditë</td></tr>
</tbody>
</table>
<h2 id="pse">Kur ka kuptim WooCommerce</h2>
<p>WooCommerce është falas dhe punon brenda <a href="{P_WP}">WordPress-it</a>, prandaj dyqani, blogu dhe faqet e tjera menaxhohen në një vend. Të dhënat dhe kodi mbeten te ju. Paguani hostingun, domainin dhe vetëm shtesat që ju duhen.</p>
<p>Nëse shisni pak produkte dhe porositë i merrni me mesazhe, ndoshta mjafton një <a href="{P_WEB}">faqe e thjeshtë</a> me katalog. Dyqani mund të shtohet më vonë.</p>
<h2 id="shembull">Shembull</h2>
<p><a href="https://www.dentimed.ch/fr/" target="_blank" rel="noopener">Dentimed</a>: temë WooCommerce me porosi, me funksione të ndërtuara rreth katalogut të klientit.</p>
<h2 id="procesi">Si e ndërtojmë</h2>
<ol>
<li><strong>Plani i katalogut.</strong> Rendisim produktet, kategoritë dhe variantet.</li>
<li><strong>Dizajni dhe zhvillimi.</strong> Ndërtoj faqet e dyqanit në stilin e brendit tuaj.</li>
<li><strong>Pagesat dhe dërgesa.</strong> I konfiguroj sipas rregullave tuaja.</li>
<li><strong>Porosi prove.</strong> Provojmë të gjithë rrugën, nga produkti te emaili i porosisë.</li>
<li><strong>Lansimi.</strong> Ju tregoj si të shtoni produkte dhe si t'i menaxhoni porositë.</li>
</ol>''',
 [("Sa kushton një dyqan online në Kosovë?",f'Te unë, një dyqan online me WooCommerce fillon nga rreth 1.000 €. Çmimin e ndryshojnë numri i produkteve, variantet, pagesat dhe lidhjet me sisteme të tjera. Shihni <a href="{PRICING}">të gjitha çmimet fillestare</a>.'),
  ("A mund të pranoj pagesa me kartelë?","Po, nëse keni marrëveshje me një bankë ose ofrues pagesash që punon në Kosovë dhe lidhet me WooCommerce. Kushtet dhe tarifat i cakton ofruesi, prandaj pyeteni para se të nisë projekti."),
  ("A mund të kem pagesë në dorëzim?","Po. WooCommerce e ka këtë mundësi të gatshme dhe mund ta kufizojmë vetëm për zonat ku dërgoni."),
  ("A i shtoj vetë produktet?","Po. Shtoni emrin, fotot, çmimin dhe stokun nga paneli. Nëse keni shumë produkte, mund të importohen nga një tabelë."),
  ("A mund ta shndërroj faqen ekzistuese në dyqan?","Nëse faqja është në WordPress, zakonisht po. Së pari kontrolloj temën dhe hostingun, pastaj ju them nëse ia vlen shtesa apo rindërtimi.")],
 "Krijimi i dyqanit online me WooCommerce",1000,"Rruga e porosisë në një dyqan online: katalogu, produkti, shporta, porosia dhe dërgesa",
 alternates=[("en","/services/woocommerce-development/"),("sq",P_SHOP)])
