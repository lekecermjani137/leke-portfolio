from layout import *

def service_ld(path, name, desc, stype):
    url = SITE + path
    return [
      {"@type":"WebPage","@id":url+"#webpage","url":url,"name":name,"description":desc,"inLanguage":"en",
       "isPartOf":{"@id":SITE+"/#website"},"about":{"@id":url+"#service"},"primaryImageOfPage":img_url(path),"dateModified":MODIFIED},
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
("Do you work with businesses in Prishtina and the rest of Kosovo?",
 "Yes. I'm based in Prishtina (Pristina) and work with businesses anywhere in Kosovo. Most projects run fully online, and we can meet in person in Prishtina when that helps."),
("Can you work with agencies outside Kosovo?",
 "Yes. Since 2022 I've worked remotely with US teams at Hennessey Digital, using Git, Jira and Agile sprints. Kosovo uses Central European Time, which overlaps with UK, EU and US East Coast working hours."),
("What do I need before we start?",
 "Ideally a finished design in Figma or Adobe XD and a list of the pages you need. If you don't have a design yet, a brief with examples of sites you like is enough to start a conversation."),
("Are your quotes fixed-price?",
 "Yes. After reviewing your design or brief, I send a fixed quote with a timeline and milestones, so you know the cost before work starts. Changes outside the agreed scope are quoted separately."),
("What hosting does a WordPress site need?",
 "A host with a current PHP version, SSL, daily backups and a staging environment covers most business sites. Managed WordPress hosting adds server-level caching and updates. WooCommerce stores need more resources than brochure sites, so check the plan's limits before launch."),
("What does WordPress maintenance involve?",
 "Regular updates to WordPress core, plugins and the PHP version, tested backups, uptime and security monitoring, and checks that forms and checkout still work after updates. Agree with your developer or host who is responsible for each of these after launch."),
("Will I own the website and code?",
 "Yes. The theme is built for your project and handed over with the site. You keep full access to WordPress, hosting and the code."),
]
body = section(f'''<p class="answer">I'm Leke Cermjani, a WordPress developer in Kosovo based in Prishtina (Pristina). I build custom WordPress themes from Figma and Adobe XD designs, make them editable with Advanced Custom Fields, and develop WooCommerce stores for businesses in Kosovo and teams abroad.</p>
<p>This page covers my WordPress work. For an overview of everything I build as a <a href="/">web developer in Prishtina</a>, including PHP, JavaScript and API integrations, see the home page.</p>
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
<p>I've worked as a web developer since June 2020: first at two Prishtina agencies, <strong>BBROS</strong> and <strong>Frakton</strong>, and since March 2022 remotely at <strong>Hennessey Digital</strong>, a US digital marketing agency. WordPress has been the main part of my work in all three roles. I hold a Bachelor in Computer Science and Engineering from the University of Business and Technology in Prishtina.</p>
<h2 id="process">How a project works</h2>
<ol>
<li><strong>Brief and quote.</strong> You send a design or brief. I ask questions and reply with a fixed quote and timeline.</li>
<li><strong>Theme build.</strong> I hand-code the theme and set up ACF fields so every section is editable.</li>
<li><strong>Review.</strong> You review the site on a staging link and request changes.</li>
<li><strong>Launch and handover.</strong> I launch the site, check speed and SEO basics, and show your team how to edit it.</li>
</ol>
<h2 id="guides">Guides for hiring a developer in Kosovo</h2>
<ul>
<li><a href="/blog/how-to-hire-a-web-developer-in-kosovo/">How to hire a web developer in Kosovo</a>: a checklist covering scope, portfolios, questions to ask and written terms.</li>
<li><a href="/blog/why-hire-a-web-developer-in-kosovo/">Why hire a web developer in Kosovo</a>: time-zone overlap, euro invoicing, English and Albanian, and when a developer isn't the right fit.</li>
<li><a href="/blog/figma-to-wordpress-handoff-checklist/">Figma to WordPress handoff checklist</a>: how to prepare a design file before the build.</li>
</ul>
<h2 id="faq">Frequently asked questions</h2>
{faq_html(faq)}''') + related(rel(p))
pages.append(dict(path=p, title="WordPress Developer in Kosovo | Leke Cermjani, Prishtina",
  desc="Hire a WordPress developer in Kosovo. Leke Cermjani builds custom WordPress themes, ACF and WooCommerce sites from Prishtina for local and remote clients.",
  eyebrow="WordPress developer, Prishtina", h1="WordPress developer in Kosovo.",
  lede="Custom WordPress themes, ACF and WooCommerce from Prishtina, for businesses in Kosovo and teams abroad.",
  body=body, crumbs=[("/","Home"),(p,"WordPress developer in Kosovo")], alternates=[("en",p),("sq","/sq/zhvillues-wordpress-kosove/")],
  ld_nodes=service_ld(p,"WordPress Developer in Kosovo","WordPress web development in Kosovo: custom themes, ACF and WooCommerce sites built in Prishtina.","WordPress development")+[faq_ld(SITE+p,faq)],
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
("How long does a custom theme take?",
 "It depends on how many unique templates the design has and which integrations the site needs. After reviewing your design, I send a fixed timeline together with the quote."),
("How much does a custom WordPress theme cost?",
 "Each project gets a fixed quote based on the number of templates, the content model and any integrations. Send your design or a brief and I'll reply with a price before any work starts."),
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
<h2>Who a custom theme is for</h2>
<ul>
<li>Businesses with a finished brand and design that a template can't reproduce faithfully.</li>
<li>Marketing teams that publish often and need a simple, labelled editor rather than a page builder.</li>
<li>Agencies that need a developer to turn their designs into themes their clients can maintain.</li>
<li>Sites where speed and Core Web Vitals directly affect leads or sales.</li>
</ul>
<h2>Example project</h2>
<p><a href="https://anthonyellislaw.com" target="_blank" rel="noopener">Anthony Ellis Law</a>: a custom WordPress theme built from a Figma design, with ACF templates for each page type and schema markup.</p>
<h2>Integrations and custom features</h2>
<p>A custom theme can do more than display content. I connect WordPress to third-party services through the REST API, custom endpoints and AJAX, including OpenAI-powered features, CRM and form integrations, and custom post type data that feeds filters and listings.</p>
<h2>How a theme project runs</h2>
<ol>
<li><strong>Review the design.</strong> I go through every template and component and list questions before quoting.</li>
<li><strong>Plan the content model.</strong> We agree on post types, taxonomies and the ACF fields each section needs.</li>
<li><strong>Build and test.</strong> I code the theme in Git, test it across browsers and devices, and check Core Web Vitals.</li>
<li><strong>Staging review.</strong> You review the site on a staging link and request changes.</li>
<li><strong>Launch and handover.</strong> I deploy to production and walk your team through editing.</li>
</ol>
<h2>Related reading</h2>
<ul>
<li><a href="/blog/custom-wordpress-theme-vs-page-builder/">Custom WordPress theme vs. page builder: which to choose?</a></li>
<li><a href="/blog/acf-flexible-content-guide/">ACF flexible content: a practical guide</a></li>
<li><a href="/blog/acf-blocks-vs-flexible-content/">ACF blocks vs. flexible content: which should you use?</a></li>
<li><a href="/blog/wordpress-core-web-vitals-checklist/">WordPress Core Web Vitals checklist</a></li>
<li><a href="/blog/figma-to-wordpress-handoff-checklist/">Figma to WordPress handoff checklist</a></li>
</ul>
<h2>Frequently asked questions</h2>
{faq_html(faq)}''') + related(rel(p))
pages.append(dict(path=p, title="Custom WordPress Theme Developer for Hire | Leke Cermjani",
  desc="Hire a custom WordPress theme developer. I hand-code fast themes from your Figma or Adobe XD design, with ACF fields your team can edit without code.",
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
("Can you set up hosting and launch the store?",
 "Yes. I handle site setup, migrations and staging-to-production deployments, so the store is tested on staging before it goes live."),
("How much does a WooCommerce store cost?",
 "Every store gets a fixed quote based on the number of templates, products and integrations it needs. Send your design or a list of requirements and I'll reply with a price and timeline."),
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
<h2>Example project</h2>
<p><a href="https://www.dentimed.ch/fr/" target="_blank" rel="noopener">Dentimed</a>: a custom WooCommerce theme with custom store functionality built around the client's catalogue.</p>
<h2>Who it's for</h2>
<ul>
<li>Shops in Kosovo and abroad that want a store matching their brand rather than a stock template.</li>
<li>Businesses already on WordPress that want to add a store without moving platforms.</li>
<li>Existing WooCommerce stores that need redesigned templates, speed fixes or new features.</li>
</ul>
<h2>What affects the quote and timeline</h2>
<p>Every store gets a fixed quote, and these are the things that move it most:</p>
<ul>
<li><strong>Number of unique templates:</strong> shop, category, product, cart, checkout, account and any landing pages.</li>
<li><strong>Catalogue complexity:</strong> simple products versus variations, bundles, subscriptions or custom product data.</li>
<li><strong>Checkout changes:</strong> extra fields, delivery dates, custom shipping rules or a redesigned checkout.</li>
<li><strong>Integrations:</strong> payment gateways, shipping carriers, invoicing, ERP or CRM connections.</li>
<li><strong>Migration:</strong> moving products, customers and orders from another platform.</li>
</ul>
<h2>What you receive at launch</h2>
<ul>
<li>The custom theme in a Git repository, with full ownership of the code.</li>
<li>Admin access to WordPress, WooCommerce and every extension, registered to your business.</li>
<li>A list of plugins and licences with renewal dates.</li>
<li>A walkthrough of adding products, managing orders and editing store content.</li>
</ul>
<h2>Store setup and operations</h2>
<p>Beyond templates, I configure what the store needs to run day to day: payment gateways, shipping zones and rates, inventory settings, tax options and order emails. Custom product data and store features are built in PHP so they stay maintainable as the store grows.</p>
<h2>Related reading</h2>
<ul>
<li><a href="/blog/woocommerce-checkout-customization/">WooCommerce checkout customization: a practical guide</a></li>
<li><a href="/blog/wordpress-core-web-vitals-checklist/">WordPress Core Web Vitals checklist</a></li>
<li><a href="/blog/custom-wordpress-theme-vs-page-builder/">Custom WordPress theme vs. page builder: which to choose?</a></li>
<li><a href="/blog/acf-flexible-content-guide/">ACF flexible content: a practical guide</a></li>
</ul>

<h2>Frequently asked questions</h2>
{faq_html(faq)}''') + related(rel(p))
pages.append(dict(path=p, title="WooCommerce Development Services | Leke Cermjani, Kosovo",
  desc="Custom WooCommerce stores with branded product, cart and checkout pages, built on hand-coded WordPress themes by Leke Cermjani, web developer in Kosovo.",
  eyebrow="Service", h1="WooCommerce development.",
  lede="Online stores built on custom WordPress themes, with product, cart and checkout pages that match your brand.",
  body=body, crumbs=[("/","Home"),("/services/","Services"),(p,"WooCommerce development")], alternates=[("en",p),("sq","/sq/dyqan-online/")],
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
("Can I work with my designer during the build?",
 "Yes. I can share a staging link early so your designer can review pages as they're built, and I'll raise questions about missing states or breakpoints as they come up."),
("Do you build Figma designs with Elementor?",
 "I usually hand-code the theme for speed and a cleaner editor, but I can build with Elementor when a client prefers it. I explain the trade-offs in <a href=\"/blog/custom-wordpress-theme-vs-page-builder/\">this comparison</a>."),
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
<h2>Example project</h2>
<p><a href="https://anthonyellislaw.com" target="_blank" rel="noopener">Anthony Ellis Law</a>: a custom WordPress theme built from a Figma design, with ACF templates and schema markup.</p>
<h2>Who it's for</h2>
<ul>
<li>Designers and agencies who need a developer to build their Figma designs in WordPress.</li>
<li>Businesses that commissioned a design and now need it turned into an editable site.</li>
<li>Teams moving from a template theme to a design of their own.</li>
</ul>
<h2>How a Figma build runs</h2>
<ol>
<li><strong>File review.</strong> I go through every frame and component and send questions about missing states or breakpoints.</li>
<li><strong>Quote and content model.</strong> You get a fixed quote, and we agree which sections become ACF layouts or blocks.</li>
<li><strong>Build on staging.</strong> I code the theme in Git and share a staging link so you and your designer can review pages as they're built.</li>
<li><strong>Design review.</strong> We compare each template with the Figma frames side by side and fix any differences.</li>
<li><strong>Launch and handover.</strong> I deploy the site and walk your team through editing it.</li>
</ol>
<h2>What affects the quote and timeline</h2>
<ul>
<li><strong>Number of unique templates</strong> in the design, not the number of pages.</li>
<li><strong>Breakpoints provided:</strong> desktop-only designs need extra decisions for tablet and mobile.</li>
<li><strong>Interactions and animations</strong> such as sliders, filters, tabs and scroll effects.</li>
<li><strong>Content entry:</strong> whether I add your text and images or your team does.</li>
<li><strong>Integrations</strong> such as forms, CRMs, booking tools or a WooCommerce store.</li>
</ul>
<h2>Quality checks before launch</h2>
<ul>
<li>Side-by-side comparison with the design at desktop, tablet and mobile widths.</li>
<li>Testing in Chrome, Safari, Firefox and Edge on desktop and mobile.</li>
<li>Lighthouse and Core Web Vitals checks, with images compressed and lazy-loaded.</li>
<li>Heading structure, alt text and keyboard navigation reviewed for accessibility and SEO.</li>
</ul>
<h2>Related reading</h2>
<ul>
<li><a href="/blog/figma-to-wordpress-handoff-checklist/">Figma to WordPress handoff checklist</a></li>
<li><a href="/blog/acf-flexible-content-guide/">ACF flexible content: a practical guide</a></li>
<li><a href="/blog/acf-blocks-vs-flexible-content/">ACF blocks vs. flexible content: which should you use?</a></li>
<li><a href="/blog/custom-wordpress-theme-vs-page-builder/">Custom WordPress theme vs. page builder: which to choose?</a></li>
</ul>

<h2>Frequently asked questions</h2>
{faq_html(faq)}''') + related(rel(p))
pages.append(dict(path=p, title="Figma to WordPress Development Service | Leke Cermjani",
  desc="Turn your Figma or Adobe XD design into a responsive, pixel-accurate WordPress site, editable with ACF. Built by Leke Cermjani, web developer in Kosovo.",
  eyebrow="Service", h1="Figma &amp; Adobe XD to WordPress.",
  lede="Your design turned into a responsive, pixel-accurate WordPress theme, with every section editable.",
  body=body, crumbs=[("/","Home"),("/services/","Services"),(p,"Figma to WordPress")],
  ld_nodes=service_ld(p,"Figma to WordPress","Conversion of Figma, Adobe XD and PSD designs into custom, editable WordPress themes.","Figma to WordPress conversion")+[faq_ld(SITE+p,faq)]))

# ---------- services hub ----------
p="/services/"
cards = "\n".join(f'<li><a href="{u}"><span class="kicker">Service</span><h2>{t}</h2><p>{d}</p></a></li>' for u,(_,t,d) in SVC.items())
hub_faq=[
("Which WordPress service do I need?",
 "If you have a finished design, start with Figma to WordPress. If you need a full site with an editor built around your content, choose custom theme development. If you sell online, choose WooCommerce development. Not sure? Send a short brief and I'll recommend a scope."),
("Do you work with agencies as well as businesses?",
 "Yes. I build sites directly for businesses in Kosovo and work with agencies and in-house teams abroad that need an extra WordPress developer for design-to-code builds."),
("Can you take over an existing WordPress site?",
 "Yes. I can review an existing theme and plugins, fix speed and technical SEO issues, and add new templates or ACF sections without rebuilding everything."),
]
body = section(f'''<p class="answer">I offer four WordPress development services: custom WordPress themes, WooCommerce stores, Figma and Adobe XD to WordPress builds, and WordPress development for businesses in Kosovo. Every project is hand-coded, editable with Advanced Custom Fields (ACF), and built for speed and technical SEO.</p>
<p>All four services share the same foundation. I write the theme in HTML, SCSS, JavaScript and PHP, set up ACF fields and custom post types so your team can manage content, and test every template across browsers and screen sizes before launch. The difference is the starting point and the main goal of the project.</p>
<h2 id="choose">Which service fits your project?</h2>
<table>
<thead><tr><th scope="col">Your situation</th><th scope="col">Best fit</th></tr></thead>
<tbody>
<tr><td>You have a Figma or Adobe XD design and need it built exactly as drawn.</td><td><a href="/services/figma-to-wordpress/">Figma &amp; Adobe XD to WordPress</a></td></tr>
<tr><td>You need a new site with a content editor designed around your pages.</td><td><a href="/services/custom-wordpress-theme-development/">Custom WordPress theme development</a></td></tr>
<tr><td>You sell products online or want to move a store to WordPress.</td><td><a href="/services/woocommerce-development/">WooCommerce development</a></td></tr>
<tr><td>You're a business in Kosovo looking for a local developer you can meet.</td><td><a href="/wordpress-developer-kosovo/">WordPress developer in Kosovo</a></td></tr>
</tbody>
</table>
<h2 id="included">What every project includes</h2>
<ul>
<li>A custom theme built for your site, not a modified template.</li>
<li>Editable sections with ACF, so new pages don't need a developer.</li>
<li>Responsive layouts checked at desktop, tablet and mobile widths.</li>
<li>Core Web Vitals and Lighthouse checks before launch.</li>
<li>Semantic headings, schema markup and clean URLs for search.</li>
<li>A walkthrough of the editor, plus full ownership of the code.</li>
</ul>
<h2 id="process">How a project runs</h2>
<ol>
<li><strong>Brief:</strong> you send a design or a short brief, and I ask questions.</li>
<li><strong>Quote:</strong> you get a fixed price and a schedule with milestones.</li>
<li><strong>Build:</strong> I build the theme and share a staging link for review.</li>
<li><strong>Launch:</strong> I test, launch and show your team how to edit the site.</li>
</ol>
<h2 id="pricing">How projects are priced</h2>
<p>Every project gets a fixed quote before work starts. The price depends on the number of unique page templates, whether a finished design exists, the content model (post types and editable sections), integrations such as stores, forms or CRMs, and whether I handle content entry. Changes outside the agreed scope are quoted separately, so there are no surprise costs.</p>
<h2 id="guides">Guides before you start</h2>
<ul>
<li><a href="/blog/how-to-hire-a-web-developer-in-kosovo/">How to hire a web developer in Kosovo</a></li>
<li><a href="/blog/figma-to-wordpress-handoff-checklist/">Figma to WordPress handoff checklist</a></li>
<li><a href="/blog/custom-wordpress-theme-vs-page-builder/">Custom WordPress theme vs. page builder</a></li>
<li><a href="/blog/woocommerce-checkout-customization/">WooCommerce checkout customization</a></li>
<li><a href="/blog/wordpress-core-web-vitals-checklist/">WordPress Core Web Vitals checklist</a></li>
</ul>
<h2 id="faq">Frequently asked questions</h2>
{faq_html(hub_faq)}''') + f'''
  <section class="sec services">
    <div class="wrap">
      <div class="sec-head"><span class="tag">Services</span><h2>All WordPress services.</h2></div>
      <ul class="cards">
{cards.replace("<h2>","<h3>").replace("</h2>","</h3>")}
      </ul>
    </div>
  </section>'''
pages.append(dict(path=p, title="WordPress Development Services | Leke Cermjani, Kosovo",
  desc="WordPress development services from Leke Cermjani, web developer in Kosovo: custom themes, WooCommerce, Figma to WordPress, ACF, speed and AI features.",
  eyebrow="Services", h1="WordPress development services.",
  lede="Custom themes, WooCommerce stores and design-to-code builds, from a web developer in Prishtina, Kosovo.",
  body=body, crumbs=[("/","Home"),(p,"Services")], image_alt="Four WordPress services by Leke Cermjani: custom themes, WooCommerce, Figma to WordPress and local development in Kosovo",
  ld_nodes=[{"@type":"CollectionPage","@id":SITE+p+"#webpage","url":SITE+p,"name":"WordPress development services","isPartOf":{"@id":SITE+"/#website"},"inLanguage":"en","primaryImageOfPage":img_url(p),"dateModified":MODIFIED,
    "hasPart":[{"@type":"Service","@id":SITE+u+"#service","name":t,"url":SITE+u} for u,(_,t,_d) in SVC.items()]},faq_ld(SITE+p,hub_faq)]))

SVC_ALT = {
 "/wordpress-developer-kosovo/": "Working-hours overlap chart: 9:00 to 17:00 in Prishtina (CET) compared with London and New York in winter time",
 "/services/custom-wordpress-theme-development/": "Custom WordPress theme process: design, theme build in HTML, SCSS, JavaScript and PHP, ACF fields, speed and SEO, launch",
 "/services/woocommerce-development/": "WooCommerce store flow with custom templates for the shop, product page, cart, checkout and order emails",
 "/services/figma-to-wordpress/": "Figma to WordPress workflow: a Figma design built into a responsive theme for desktop, tablet and mobile, editable in WordPress",
}
for _pg in pages:
    _pg.setdefault("image_alt", SVC_ALT.get(_pg["path"]))
    _pg.setdefault("meta_line", f'By <a href="/" style="color:inherit">Leke Cermjani</a> · Updated <time datetime="{MODIFIED}">{MODIFIED_LABEL}</time>')
