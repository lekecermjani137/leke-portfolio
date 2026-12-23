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
<p>Ju duhet kur klientët do të porosisin drejtpërdrejt në faqe. Përpara se të nisni, mendoni për produktet, dërgesën, kthimet dhe mënyrat e pagesës, sepse këto përcaktojnë pjesën më të madhe të punës.</p>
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
<p>Doni një shumë të saktë? <a href="mailto:lekecermjani@gmail.com">Më shkruani me pak fjalë çfarë ju duhet</a> dhe ju kthej ofertë me çmim fiks dhe afat. Mund të shihni edhe <a href="/sq/#work">punët e mia</a> dhe <a href="/sq/#services">shërbimet që ofroj</a>.</p>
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
