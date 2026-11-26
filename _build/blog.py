from layout import *
from services import section

def article_ld(path, headline, desc, date=TODAY):
    url=SITE+path
    return [{"@type":"BlogPosting","@id":url+"#article","mainEntityOfPage":url,"url":url,"headline":headline,"description":desc,
             "image":OGI,"datePublished":date,"dateModified":date,"inLanguage":"en",
             "author":{"@id":PERSON},"publisher":{"@id":PERSON},"isPartOf":{"@id":SITE+"/blog/#blog"}}]

def toc(items):
    return '<nav class="toc" aria-label="On this page"><b>On this page</b><ol>'+''.join(f'<li><a href="#{i}">{t}</a></li>' for i,t in items)+'</ol></nav>'

def art_section(tocitems, inner):
    return f'''
  <section class="sec light">
    <div class="wrap layout">
      {toc(tocitems)}
      <article class="prose">
{inner}
{author_html()}
      </article>
    </div>
  </section>'''

META = 'By <a href="/" style="color:inherit">Leke Cermjani</a> · Published <time datetime="2026-11-26">November 26, 2026</time>'
posts=[]

# ---------- A ----------
p="/blog/custom-wordpress-theme-vs-page-builder/"
faq=[("Is a custom WordPress theme faster than a page builder?","Usually, yes, because it loads only the code one site needs. A well-configured page builder site can still be fast, so measure real pages with PageSpeed Insights rather than assuming."),
("Can I switch from a page builder to a custom theme later?","Yes, but content built inside a page builder is stored in that builder's format, so pages usually need to be rebuilt in the new theme. Plan it as a redesign, not a quick switch.")]
inner=f'''<p class="answer">A custom WordPress theme is coded for one site and loads only what that site needs, so it's usually faster and easier to edit safely. A page builder such as Elementor lets non-developers design pages by drag and drop, at the cost of heavier markup. Choose custom for performance and long-term brand sites; choose a builder when frequent layout freedom matters most.</p>
<h2 id="difference">What's the difference?</h2>
<p>A <strong>custom theme</strong> is written for one site. Its templates, styles and scripts come from that site's design, and editable content is usually handled with fields, for example with Advanced Custom Fields (ACF).</p>
<p>A <strong>page builder</strong> is a plugin that adds a visual, drag-and-drop editor to WordPress. Elementor is the best-known example. Editors can create new layouts without code, using the builder's widgets.</p>
<h2 id="comparison">Side-by-side comparison</h2>
<table>
<thead><tr><th scope="col">Aspect</th><th scope="col">Custom theme + ACF</th><th scope="col">Page builder</th></tr></thead>
<tbody>
<tr><td>Code loaded per page</td><td>Only what the design needs</td><td>Builder framework plus widget code</td></tr>
<tr><td>Editing</td><td>Structured fields and blocks, hard to break the design</td><td>Full visual freedom, easier to drift off-brand</td></tr>
<tr><td>New layouts</td><td>Need a developer to add new block types</td><td>Editors can build them</td></tr>
<tr><td>Upfront cost</td><td>Higher, because more is built by hand</td><td>Lower for simple sites</td></tr>
<tr><td>Long-term maintenance</td><td>Fewer plugin dependencies</td><td>Tied to the builder's updates and licensing</td></tr>
</tbody>
</table>
<h2 id="performance">Performance and Core Web Vitals</h2>
<p>Google measures page experience with <a href="https://web.dev/articles/vitals" rel="noopener" target="_blank">Core Web Vitals</a>. A page is considered "good" when Largest Contentful Paint is 2.5 seconds or less, Interaction to Next Paint is 200 milliseconds or less, and Cumulative Layout Shift is 0.1 or less.</p>
<p>Page builders can meet these thresholds, but they start with more CSS, JavaScript and nested markup to optimize away. A custom theme starts lean, so there's less to fix. Whichever route you choose, test real pages with <a href="https://pagespeed.web.dev/" rel="noopener" target="_blank">PageSpeed Insights</a>.</p>
<h2 id="editing">Editing experience</h2>
<p>With ACF flexible content, editors pick from a set of predesigned sections (hero, text and image, testimonials, call to action) and fill in labelled fields. They can reorder sections and build new pages, but every section stays on-brand.</p>
<p>A page builder gives editors full control over spacing, columns and styling. That's powerful for marketing teams who experiment often, but it also makes it easier to create inconsistent pages over time.</p>
<h2 id="when">When to choose each</h2>
<h3>Choose a custom theme when</h3>
<ul><li>Speed and Core Web Vitals are a priority.</li><li>You have a finished brand design that should stay consistent.</li><li>The site will be maintained for years.</li></ul>
<h3>Choose a page builder when</h3>
<ul><li>Your team needs to create new layouts often without a developer.</li><li>The budget is tight and the design is simple.</li><li>You already run several sites on the same builder.</li></ul>
<p>I build both. Most of my projects are <a href="/services/custom-wordpress-theme-development/">custom WordPress themes</a>, and I also work with Elementor when a client prefers it.</p>
<h2 id="faq">FAQ</h2>
{faq_html(faq)}'''
posts.append(dict(path=p,title="Custom WordPress Theme vs Page Builder: Which to Choose?",
  desc="Custom WordPress theme or page builder like Elementor? Compare speed, editing, cost and maintenance, and see when each makes sense.",
  eyebrow="Blog", h1="Custom WordPress theme vs. page builder.",
  lede="How they differ in speed, editing, cost and maintenance, and how to choose for your site.",
  body=art_section([("difference","The difference"),("comparison","Comparison"),("performance","Performance"),("editing","Editing"),("when","When to choose each"),("faq","FAQ")],inner),
  crumbs=[("/","Home"),("/blog/","Blog"),(p,"Custom theme vs page builder")],
  ld_nodes=article_ld(p,"Custom WordPress Theme vs Page Builder: Which to Choose?","Compare custom WordPress themes and page builders on speed, editing, cost and maintenance.")+[faq_ld(SITE+p,faq)],
  og_type="article", meta_line=META))

# ---------- B ----------
p="/blog/acf-flexible-content-guide/"
inner='''<p class="answer">ACF flexible content is a field type in Advanced Custom Fields that lets editors build a page from a list of predefined layouts, such as a hero, a text block or a gallery, in any order. Developers design and code each layout once; editors then mix and reorder them without touching code.</p>
<h2 id="what">What is ACF flexible content?</h2>
<p><a href="https://www.advancedcustomfields.com/resources/flexible-content/" rel="noopener" target="_blank">Flexible Content</a> is an ACF Pro field. It holds a set of <strong>layouts</strong>, and each layout has its own sub-fields. On the edit screen, editors click "Add row", pick a layout and fill in its fields. The theme then renders each row with a matching template.</p>
<h2 id="plan">Plan your layouts first</h2>
<p>Before creating fields, list the sections that appear across the design and group similar ones. A marketing site might use layouts such as:</p>
<ul><li>Hero (heading, text, image, buttons)</li><li>Text and image (with an image-left or image-right option)</li><li>Card grid</li><li>Testimonials</li><li>FAQ</li><li>Call to action</li></ul>
<p>Fewer, well-designed layouts with a few options are easier to maintain than many near-duplicates.</p>
<h2 id="build">Build the field group</h2>
<ol>
<li>In WordPress, go to <strong>ACF → Field Groups</strong> and add a new group, for example "Page sections".</li>
<li>Add a field of type <strong>Flexible Content</strong> named <code>sections</code>.</li>
<li>Add one layout per section type, with a clear label and a short name such as <code>hero</code> or <code>text_image</code>.</li>
<li>Add sub-fields to each layout.</li>
<li>Set the location rule to the page templates that should use it.</li>
</ol>
<h2 id="render">Render the layouts in your theme</h2>
<p>Keep one template part per layout so each section stays easy to find and edit:</p>
<pre><code>&lt;?php if ( have_rows( 'sections' ) ) :
  while ( have_rows( 'sections' ) ) : the_row();
    get_template_part( 'template-parts/sections/' . get_row_layout() );
  endwhile;
endif; ?&gt;</code></pre>
<p>Then create <code>template-parts/sections/hero.php</code>, <code>text_image.php</code> and so on. Inside each, read sub-fields with <code>get_sub_field()</code> and escape output with functions such as <code>esc_html()</code> and <code>esc_url()</code>.</p>
<h2 id="tips">Tips for editors and performance</h2>
<ul>
<li><strong>Name layouts the way editors talk.</strong> "Testimonials" beats "Quote slider v2".</li>
<li><strong>Customize row titles</strong> with the <code>acf/fields/flexible_content/layout_title</code> filter so collapsed rows on long pages are easy to scan.</li>
<li><strong>Load assets per section</strong> where you can, so a slider script only loads on pages that use the slider.</li>
<li><strong>Keep heading levels consistent.</strong> Give the hero the page's only H1 and use H2s for section titles.</li>
<li><strong>Consider ACF blocks</strong> if your editors prefer Gutenberg. The same layouts can be registered as blocks.</li>
</ul>
<p>Need flexible content set up on your site? See <a href="/services/custom-wordpress-theme-development/">custom WordPress theme development</a>.</p>'''
posts.append(dict(path=p,title="ACF Flexible Content: A Practical Guide for WordPress",
  desc="What ACF flexible content is, how to plan layouts, build the field group and render sections in a WordPress theme, with code and editor tips.",
  eyebrow="Blog", h1="ACF flexible content: a practical guide.",
  lede="How to plan, build and render editable page sections in WordPress with Advanced Custom Fields.",
  body=art_section([("what","What it is"),("plan","Plan layouts"),("build","Build the field group"),("render","Render in your theme"),("tips","Tips")],inner),
  crumbs=[("/","Home"),("/blog/","Blog"),(p,"ACF flexible content guide")],
  ld_nodes=article_ld(p,"ACF Flexible Content: A Practical Guide for WordPress","How to plan, build and render ACF flexible content layouts in a WordPress theme.")+[
   {"@type":"HowTo","@id":SITE+p+"#howto","name":"How to build an ACF flexible content field group","step":[
    {"@type":"HowToStep","position":1,"text":"Go to ACF, Field Groups and add a new group."},
    {"@type":"HowToStep","position":2,"text":"Add a Flexible Content field named sections."},
    {"@type":"HowToStep","position":3,"text":"Add one layout per section type with a clear label and short name."},
    {"@type":"HowToStep","position":4,"text":"Add sub-fields to each layout."},
    {"@type":"HowToStep","position":5,"text":"Set the location rule to the page templates that should use it."}]}],
  og_type="article", meta_line=META))

# ---------- C ----------
p="/blog/how-to-hire-a-web-developer-in-kosovo/"
faq=[("Do web developers in Kosovo work in English?","Many do, especially those who work with international clients. Ask for a short call and check written communication during the quote stage."),
("Can I pay a developer in Kosovo in euros?","Yes. Kosovo uses the euro, so invoices and payments are in euros. Confirm invoicing and tax details with your accountant.")]
inner=f'''<p class="answer">To hire a web developer in Kosovo, define your scope first, then shortlist developers whose portfolios match the platform you need, such as WordPress. Ask each for a fixed quote with a timeline, check how they communicate, and agree in writing on milestones, payments and code ownership before work starts.</p>
<h2 id="scope">1. Define your scope</h2>
<p>A clear brief gets you comparable quotes. Include:</p>
<ul><li>The pages or templates you need.</li><li>Whether you have a finished design (Figma, Adobe XD) or need design too.</li><li>Features such as a store, booking, multilingual content or integrations.</li><li>Your deadline and budget range.</li><li>Who will edit the site after launch.</li></ul>
<h2 id="platform">2. Choose the platform</h2>
<p>For most business sites, WordPress is a practical choice because it's widely supported and easy for teams to edit. If you need a store, WooCommerce adds ecommerce to WordPress. Look for a developer who specializes in the platform you choose rather than one who does everything.</p>
<h2 id="portfolio">3. Check portfolios and experience</h2>
<ul>
<li><strong>Live sites:</strong> open them on your phone and check speed with <a href="https://pagespeed.web.dev/" rel="noopener" target="_blank">PageSpeed Insights</a>.</li>
<li><strong>Relevant work:</strong> ask for projects similar to yours in size and features.</li>
<li><strong>Role:</strong> ask what the developer personally built on each project.</li>
<li><strong>References:</strong> ask for a client or employer you can contact.</li>
</ul>
<h2 id="questions">4. Questions to ask</h2>
<table>
<thead><tr><th>Question</th><th>Why it matters</th></tr></thead>
<tbody>
<tr><td>Will you build a custom theme or use a pre-built one?</td><td>Affects speed, flexibility and cost.</td></tr>
<tr><td>How will we edit content after launch?</td><td>You should be able to update pages without a developer.</td></tr>
<tr><td>Who owns the code and accounts?</td><td>You should own your site, hosting and domain.</td></tr>
<tr><td>How do you handle changes outside the scope?</td><td>Prevents surprise costs.</td></tr>
<tr><td>What happens after launch?</td><td>Clarifies support, updates and maintenance.</td></tr>
</tbody>
</table>
<h2 id="agreement">5. Agree on terms in writing</h2>
<p>Put the scope, milestones, payment schedule, revision rounds and handover in a written agreement. Splitting payment across milestones protects both sides.</p>
<h2 id="remote">Hiring from abroad</h2>
<p>If your company is outside Kosovo, practical details are simple: Kosovo uses Central European Time and the euro. Check overlap hours for calls, and agree on a project tool (for example Jira, Trello or Asana) and a Git repository from day one.</p>
<p>I'm a <a href="/wordpress-developer-kosovo/">WordPress developer in Kosovo</a> based in Pristina. If you'd like a quote, <a href="mailto:lekecermjani@gmail.com">send me your brief</a>.</p>
<h2 id="faq">FAQ</h2>
{faq_html(faq)}'''
posts.append(dict(path=p,title="How to Hire a Web Developer in Kosovo (Checklist)",
  desc="A practical checklist for hiring a web developer in Kosovo: define scope, choose a platform, check portfolios, ask the right questions and agree on terms.",
  eyebrow="Blog", h1="How to hire a web developer in Kosovo.",
  lede="A practical checklist for businesses in Kosovo and companies hiring remotely.",
  body=art_section([("scope","Define your scope"),("platform","Choose the platform"),("portfolio","Check portfolios"),("questions","Questions to ask"),("agreement","Agree on terms"),("remote","Hiring from abroad"),("faq","FAQ")],inner),
  crumbs=[("/","Home"),("/blog/","Blog"),(p,"How to hire a web developer in Kosovo")],
  ld_nodes=article_ld(p,"How to Hire a Web Developer in Kosovo (Checklist)","A checklist for hiring a web developer in Kosovo.")+[faq_ld(SITE+p,faq)],
  og_type="article", meta_line=META))

# ---------- blog index ----------
p="/blog/"
cards="\n".join(f'<li><a href="{x["path"]}"><span class="kicker">November 26, 2026</span><h2>{x["h1"]}</h2><p>{x["desc"]}</p></a></li>' for x in posts)
body=f'''
  <section class="sec services">
    <div class="wrap">
      <ul class="cards">
{cards}
      </ul>
    </div>
  </section>'''
index=dict(path=p,title="WordPress Development Blog | Leke Cermjani",
  desc="Practical articles on WordPress development, ACF, WooCommerce and hiring a web developer in Kosovo, by Leke Cermjani.",
  eyebrow="Blog", h1="Notes on WordPress development.",
  lede="Practical guides on custom themes, ACF, WooCommerce and working with a web developer in Kosovo.",
  body=body, crumbs=[("/","Home"),(p,"Blog")],
  ld_nodes=[{"@type":"Blog","@id":SITE+p+"#blog","url":SITE+p,"name":"Leke Cermjani's WordPress development blog","author":{"@id":PERSON},"inLanguage":"en",
    "blogPost":[{"@id":SITE+x["path"]+"#article"} for x in posts]}])
posts_all = posts+[index]
