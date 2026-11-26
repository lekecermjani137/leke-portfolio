from layout import *

def service_ld(path, name, desc, stype):
    url = SITE + path
    return [
      {"@type":"WebPage","@id":url+"#webpage","url":url,"name":name,"description":desc,"inLanguage":"en",
       "isPartOf":{"@id":SITE+"/#website"},"about":{"@id":url+"#service"},"dateModified":TODAY},
      {"@type":"Service","@id":url+"#service","name":name,"serviceType":stype,"description":desc,
       "provider":{"@id":PERSON},"url":url,
       "areaServed":[{"@type":"Country","name":"Kosovo"},{"@type":"Place","name":"Worldwide (remote)"}]},
    ]

def section(inner, cls="light"):
    return f'''
  <section class="sec {cls}">
    <div class="wrap layout">
      <div></div>
      <div class="prose">
{inner}
      </div>
    </div>
  </section>'''

def related(links):
    cards = "\n".join(f'<li><a href="{u}"><span class="kicker">{k}</span><h3>{t}</h3><p>{d}</p></a></li>' for u,k,t,d in links)
    return f'''
  <section class="sec services">
    <div class="wrap">
      <div class="sec-head"><span class="tag">Related</span><h2>Related services.</h2></div>
      <ul class="cards">
{cards}
      </ul>
    </div>
  </section>'''

SVC = {
 "/wordpress-developer-kosovo/": ("Service","WordPress Developer in Kosovo","Hire a WordPress web developer in Kosovo for custom themes, ACF and WooCommerce sites."),
 "/services/custom-wordpress-theme-development/": ("Service","Custom WordPress Theme Development","Hand-coded WordPress themes built from your design, editable with ACF."),
 "/services/woocommerce-development/": ("Service","WooCommerce Development","Custom WooCommerce stores with branded product, cart and checkout pages."),
 "/services/figma-to-wordpress/": ("Service","Figma & Adobe XD to WordPress","Responsive, pixel-accurate WordPress builds from Figma and Adobe XD files."),
}
def rel(exclude):
    return [(u,"Service",t,d) for u,(_,t,d) in SVC.items() if u!=exclude][:3]

pages = []

# ---------- 1. WordPress developer Kosovo ----------
p="/wordpress-developer-kosovo/"
faq=[
("How do I hire a WordPress developer in Kosovo?",
 "Send a short brief or your design file by email. I reply with questions, then a fixed quote and timeline. Work starts once the scope is agreed, and you get progress updates at each milestone."),
("Do you work with businesses in Pristina and the rest of Kosovo?",
 "Yes. I'm based in Pristina and work with businesses anywhere in Kosovo. Most projects run fully online, and we can meet in person in Pristina when that helps."),
("Can you work with agencies outside Kosovo?",
 "Yes. Since 2022 I've worked remotely with US teams at Hennessey Digital, using Git, Jira and Agile sprints. Kosovo uses Central European Time, which overlaps with UK, EU and US East Coast working hours."),
("What do I need before we start?",
 "Ideally a finished design in Figma or Adobe XD and a list of the pages you need. If you don't have a design yet, a brief with examples of sites you like is enough to start a conversation."),
("Will I own the website and code?",
 "Yes. The theme is built for your project and handed over with the site. You keep full access to WordPress, hosting and the code."),
]
body = section(f'''<p class="answer">I'm Leke Cermjani, a WordPress web developer in Kosovo based in Pristina. I build custom WordPress themes from Figma and Adobe XD designs, make them editable with Advanced Custom Fields, and develop WooCommerce stores for businesses in Kosovo and teams abroad.</p>
<h2 id="what-i-build">What I build</h2>
<p>Every project is a hand-coded WordPress theme, not a reskinned template. That keeps pages fast and gives your team an editor built around your content.</p>
<ul>
<li><a href="/services/custom-wordpress-theme-development/">Custom WordPress theme development</a>: themes coded in HTML, SCSS, JavaScript and PHP, matched to your design.</li>
<li><a href="/services/woocommerce-development/">WooCommerce development</a>: online stores with branded product, cart and checkout pages.</li>
<li><a href="/services/figma-to-wordpress/">Figma and Adobe XD to WordPress</a>: responsive builds tested across modern browsers and screen sizes.</li>
<li>Dynamic content with ACF: flexible content blocks, custom post types and theme options.</li>
<li>Speed and technical SEO: Core Web Vitals work, schema markup and semantic HTML.</li>
<li>AI-powered features: content tools, chat widgets and workflow automation built with OpenAI and other AI APIs.</li>
</ul>
<h2 id="why-kosovo">Why hire a web developer based in Kosovo</h2>
<p>For businesses in Kosovo, working with a local developer means meetings in your own time zone, invoicing in euros and someone who understands the local market. For agencies and companies abroad, it means an experienced developer with good time-zone overlap:</p>
<table>
<thead><tr><th>Factor</th><th>What it means for your project</th></tr></thead>
<tbody>
<tr><td>Time zone</td><td>Kosovo uses Central European Time (CET/CEST), the same as Berlin, Paris and Rome, with morning overlap for US East Coast teams.</td></tr>
<tr><td>Currency</td><td>Kosovo uses the euro, so quotes and invoices are simple for EU clients.</td></tr>
<tr><td>Communication</td><td>All project communication, documentation and code comments are in English. Albanian is available for local clients.</td></tr>
<tr><td>Remote experience</td><td>Since March 2022 I've worked remotely with US-based teams in a Git-based Agile workflow.</td></tr>
</tbody>
</table>
<h2 id="experience">Experience</h2>
<p>I've worked as a web developer since June 2020: first at two Pristina agencies, <strong>BBROS</strong> and <strong>Frakton</strong>, and since March 2022 remotely at <strong>Hennessey Digital</strong>, a US digital marketing agency. Across those roles I've completed 200+ WordPress projects. I hold a Bachelor in Computer Science and Engineering from the University of Business and Technology in Pristina.</p>
<h2 id="process">How a project works</h2>
<ol>
<li><strong>Brief and quote.</strong> You send a design or brief. I ask questions and reply with a fixed quote and timeline.</li>
<li><strong>Theme build.</strong> I hand-code the theme and set up ACF fields so every section is editable.</li>
<li><strong>Review.</strong> You review the site on a staging link and request changes.</li>
<li><strong>Launch and handover.</strong> I launch the site, check speed and SEO basics, and show your team how to edit it.</li>
</ol>
<h2 id="faq">Frequently asked questions</h2>
{faq_html(faq)}''') + related(rel(p))
pages.append(dict(path=p, title="WordPress Developer in Kosovo | Leke Cermjani, Pristina",
  desc="Hire a WordPress web developer in Kosovo. Leke Cermjani builds custom themes, ACF and WooCommerce sites from Pristina for local and remote clients.",
  eyebrow="Web developer in Kosovo", h1="WordPress developer in Kosovo.",
  lede="Custom WordPress themes, ACF and WooCommerce from Pristina, for businesses in Kosovo and teams abroad.",
  body=body, crumbs=[("/","Home"),(p,"WordPress developer in Kosovo")],
  ld_nodes=service_ld(p,"WordPress Developer in Kosovo","WordPress web development in Kosovo: custom themes, ACF and WooCommerce sites built in Pristina.","WordPress development")+[faq_ld(SITE+p,faq)],
  ))

# ---------- 2. Custom themes ----------
p="/services/custom-wordpress-theme-development/"
faq=[
("What is a custom WordPress theme?",
 "A custom WordPress theme is a theme written for one specific site, based on its own design, instead of a pre-built template from a marketplace. It includes only the templates, styles and scripts that site needs."),
("Is a custom theme better than a page builder?",
 "It depends on the project. A custom theme usually loads less code and gives you a cleaner editor, while a page builder gives more drag-and-drop freedom. I compare both in <a href=\"/blog/custom-wordpress-theme-vs-page-builder/\">this article</a>, and I build with Elementor when a client prefers it."),
("Can my team still edit pages without a developer?",
 "Yes. I use ACF flexible content so your team can add, reorder and edit sections such as heroes, text blocks, galleries and calls to action from the WordPress editor."),
("Do you build Gutenberg blocks?",
 "Yes. I work with Gutenberg and can build editable sections as ACF blocks when you prefer the block editor."),
]
body = section(f'''<p class="answer">Custom WordPress theme development means coding a theme specifically for your site, from your own design, instead of adapting a pre-built template. I hand-code themes in HTML, SCSS, JavaScript and PHP and make every section editable with Advanced Custom Fields.</p>
<h2>What's included</h2>
<ul>
<li>Page templates matched to your Figma or Adobe XD design, responsive on every screen size.</li>
<li>Editable sections with ACF flexible content, repeaters and options pages.</li>
<li>Custom post types and taxonomies for content such as team members, services, locations or case studies.</li>
<li>Clean, semantic HTML with a single H1 per page, logical headings and accessible navigation.</li>
<li>Schema markup and Core Web Vitals checks before launch.</li>
<li>Version control in Git and a clear handover of the theme code.</li>
</ul>
<h2>Why hand-code the theme</h2>
<p>Marketplace themes and page builders are built to cover thousands of use cases, so they often ship code your site never uses. A theme written for one site loads only what that site needs, which makes it easier to keep pages fast and to pass Google's <a href="https://web.dev/articles/vitals" rel="noopener" target="_blank">Core Web Vitals</a> thresholds.</p>
<p>It also gives your editors a simpler admin: fields are labelled for your content, so the person updating the site sees "Hero heading" and "Team member photo" instead of generic widget settings.</p>
<h2>Tools I use</h2>
<p>WordPress, PHP, ACF Pro, Gutenberg, SCSS, JavaScript, jQuery where needed, Tailwind CSS or Bootstrap when a project calls for them, Git, Gulp and Webpack for builds, and Docker for local environments.</p>
<h2>Frequently asked questions</h2>
{faq_html(faq)}''') + related(rel(p))
pages.append(dict(path=p, title="Custom WordPress Theme Development | Leke Cermjani",
  desc="Hand-coded custom WordPress themes built from your Figma or Adobe XD design and made editable with ACF. Fast, clean code from a web developer in Kosovo.",
  eyebrow="Service", h1="Custom WordPress theme development.",
  lede="Themes coded by hand from your design, with no page-builder bloat, and fully editable with ACF.",
  body=body, crumbs=[("/","Home"),("/services/","Services"),(p,"Custom WordPress themes")],
  ld_nodes=service_ld(p,"Custom WordPress Theme Development","Hand-coded custom WordPress themes built from a client's design and made editable with Advanced Custom Fields.","Custom WordPress theme development")+[faq_ld(SITE+p,faq)]))

# ---------- 3. WooCommerce ----------
p="/services/woocommerce-development/"
faq=[
("What is WooCommerce?",
 "WooCommerce is a free, open-source ecommerce plugin for WordPress. It adds products, a cart, checkout and order management to a WordPress site, and it can be extended with payment, shipping and tax plugins."),
("Can you customize the WooCommerce checkout?",
 "Yes. I style the cart and checkout to match your brand and can add or remove fields, adjust layouts and integrate the payment and shipping options your store needs."),
("Can you work on an existing WooCommerce store?",
 "Yes. I can redesign templates, fix layout and speed issues, and add new features to an existing store."),
("Which payment gateways can you set up?",
 "That depends on where your business is registered and which providers support your country. I'll help you confirm what's available and integrate the gateway you choose through its official WooCommerce plugin."),
]
body = section(f'''<p class="answer">I build WooCommerce stores on custom WordPress themes, with product, cart and checkout pages styled to match your brand. Store content stays editable with ACF, so you can update banners, categories and promotions without a developer.</p>
<h2>What I can build</h2>
<ul>
<li>New WooCommerce stores built from scratch on a custom theme.</li>
<li>Custom product page layouts, including variations, galleries and related products.</li>
<li>Branded cart and checkout pages, with field and layout changes.</li>
<li>Product categories, filters and custom product data with ACF.</li>
<li>WooCommerce features for multi-site platforms.</li>
<li>Speed improvements for product and category pages.</li>
</ul>
<h2>How I approach a store</h2>
<ol>
<li><strong>Plan the catalogue.</strong> We map products, variations, categories and the data each product needs.</li>
<li><strong>Design to templates.</strong> I build the shop, category, product, cart and checkout templates from your design.</li>
<li><strong>Payments and shipping.</strong> I integrate the gateways and shipping rules you choose using their official plugins.</li>
<li><strong>Test orders.</strong> I run test purchases in the gateway's test mode before launch.</li>
<li><strong>Handover.</strong> I show your team how to add products, manage orders and edit store content.</li>
</ol>
<p>Learn more about the platform in the <a href="https://woocommerce.com/documentation/woocommerce/" rel="noopener" target="_blank">official WooCommerce documentation</a>.</p>
<h2>Frequently asked questions</h2>
{faq_html(faq)}''') + related(rel(p))
pages.append(dict(path=p, title="WooCommerce Development | Leke Cermjani, Kosovo",
  desc="Custom WooCommerce stores with branded product, cart and checkout pages, built on hand-coded WordPress themes by Leke Cermjani, web developer in Kosovo.",
  eyebrow="Service", h1="WooCommerce development.",
  lede="Online stores built on custom WordPress themes, with product, cart and checkout pages that match your brand.",
  body=body, crumbs=[("/","Home"),("/services/","Services"),(p,"WooCommerce development")],
  ld_nodes=service_ld(p,"WooCommerce Development","Custom WooCommerce store development on hand-coded WordPress themes.","WooCommerce development")+[faq_ld(SITE+p,faq)]))

# ---------- 4. Figma to WordPress ----------
p="/services/figma-to-wordpress/"
faq=[
("What does Figma to WordPress mean?",
 "Figma to WordPress is the process of turning a website design made in Figma into a working WordPress site. The design becomes a custom theme, and its sections become editable fields in WordPress."),
("Do you also convert Adobe XD and Photoshop files?",
 "Yes. I work from Figma, Adobe XD and Photoshop (PSD) files."),
("What if my design only has desktop screens?",
 "I'll build sensible tablet and mobile layouts based on the desktop design and your brand, and flag any decisions for you to review."),
("Will the site look exactly like the design?",
 "That's the goal. I match spacing, typography and layout closely, then test across modern browsers and screen sizes. Where a design detail would hurt performance or accessibility, I'll suggest an alternative."),
]
body = section(f'''<p class="answer">Figma to WordPress is the process of turning a website design made in Figma into a working WordPress site. I convert Figma, Adobe XD and Photoshop designs into responsive, pixel-accurate custom themes, with every section editable in WordPress.</p>
<h2>What you get</h2>
<ul>
<li>A custom WordPress theme that matches your design on desktop, tablet and mobile.</li>
<li>Design components rebuilt as reusable, editable ACF blocks.</li>
<li>Fonts, colors and spacing taken directly from the design file.</li>
<li>Interactions and animations built with CSS and JavaScript.</li>
<li>Cross-browser testing on current versions of Chrome, Safari, Firefox and Edge.</li>
</ul>
<h2>How to prepare your design file</h2>
<p>A well-organized file makes the build faster and more accurate:</p>
<ol>
<li><strong>Use components and styles</strong> for repeated elements such as buttons, cards and headings.</li>
<li><strong>Include mobile screens</strong> for key pages if you can.</li>
<li><strong>Name layers and pages</strong> clearly, for example "Home", "Service detail" and "Contact".</li>
<li><strong>Share export access</strong> to images and icons, or include them in the file.</li>
<li><strong>Note interactions</strong> such as hover states, menus and sliders.</li>
</ol>
<h2>Frequently asked questions</h2>
{faq_html(faq)}''') + related(rel(p))
pages.append(dict(path=p, title="Figma to WordPress Development | Leke Cermjani",
  desc="Turn your Figma or Adobe XD design into a responsive, pixel-accurate WordPress site, editable with ACF. Built by Leke Cermjani, web developer in Kosovo.",
  eyebrow="Service", h1="Figma &amp; Adobe XD to WordPress.",
  lede="Your design turned into a responsive, pixel-accurate WordPress theme, with every section editable.",
  body=body, crumbs=[("/","Home"),("/services/","Services"),(p,"Figma to WordPress")],
  ld_nodes=service_ld(p,"Figma to WordPress","Conversion of Figma, Adobe XD and PSD designs into custom, editable WordPress themes.","Figma to WordPress conversion")+[faq_ld(SITE+p,faq)]))

# ---------- services hub ----------
p="/services/"
cards = "\n".join(f'<li><a href="{u}"><span class="kicker">Service</span><h2>{t}</h2><p>{d}</p></a></li>' for u,(_,t,d) in SVC.items())
body = f'''
  <section class="sec services">
    <div class="wrap">
      <ul class="cards">
{cards}
      </ul>
    </div>
  </section>'''
pages.append(dict(path=p, title="WordPress Development Services | Leke Cermjani, Kosovo",
  desc="WordPress development services from Leke Cermjani, web developer in Kosovo: custom themes, WooCommerce, Figma to WordPress, ACF, speed and AI features.",
  eyebrow="Services", h1="WordPress development services.",
  lede="Custom themes, WooCommerce stores and design-to-code builds, from a web developer in Pristina, Kosovo.",
  body=body, crumbs=[("/","Home"),(p,"Services")],
  ld_nodes=[{"@type":"CollectionPage","@id":SITE+p+"#webpage","url":SITE+p,"name":"WordPress development services","isPartOf":{"@id":SITE+"/#website"},"inLanguage":"en",
    "hasPart":[{"@id":SITE+u+"#service"} for u in SVC]}]))
