from layout import *
from services import section
import services

def article_ld(path, headline, desc, date=TODAY, modified=None):
    url=SITE+path
    return [{"@type":"BlogPosting","@id":url+"#article","mainEntityOfPage":url,"url":url,"headline":headline,"description":desc,
             "image":img_url(path),"datePublished":date,"dateModified":modified or date,"inLanguage":"en",
             "author":{"@id":PERSON},"publisher":{"@id":PERSON},"isPartOf":{"@type":"Blog","@id":SITE+"/blog/#blog","name":"Leke Cermjani's WordPress development blog","url":SITE+"/blog/"}}]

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
UPD, UPD_LABEL = "2026-12-10", "December 10, 2026"
UPD_LINE = f' · Updated <time datetime="{UPD}">{UPD_LABEL}</time>'
posts=[]

# ---------- A ----------
p="/blog/custom-wordpress-theme-vs-page-builder/"
faq=[("Is a custom WordPress theme faster than a page builder?","Usually, yes, because it loads only the code one site needs. A well-configured page builder site can still be fast, so measure real pages with PageSpeed Insights rather than assuming."),
("Can I switch from a page builder to a custom theme later?","Yes, but content built inside a page builder is stored in that builder's format, so pages usually need to be rebuilt in the new theme. Plan it as a redesign, not a quick switch."),
("Is a custom WordPress theme more expensive?","Usually more upfront, because templates are coded by hand. Over several years the gap often narrows, since there are fewer builder licences, add-ons and performance fixes to pay for."),
("Does a custom theme work with the WordPress block editor?","Yes. A custom theme can support the block editor fully, with styles for core blocks and custom blocks built for the design, or it can use ACF fields with a simpler editing screen. The choice depends on how your team prefers to edit."),
("Can my marketing team still edit pages easily on a custom WordPress theme?","Yes, if the theme is built for it. Your team edits text, images and buttons in labelled fields or blocks, and can add, reorder or remove sections without code. Ask the developer to show you the editing screen before launch."),
("Is a page builder the same as a WordPress theme?","No. A theme controls the design of the whole site, and every WordPress site needs one. A page builder is a plugin that adds a visual editor for creating page layouts, and it runs alongside a theme."),
("Can editors still build new pages with a custom theme?","Yes. With ACF flexible content or ACF blocks, editors combine predesigned sections into new pages. What they can't do is invent new layouts, which keeps the site consistent.")]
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
<tr><td>SEO</td><td>Full control of headings, markup and speed</td><td>Can rank well, but needs more care with markup and speed</td></tr>
<tr><td>Changing it later</td><td>ACF content can often be kept and restyled</td><td>Pages usually need rebuilding</td></tr>
</tbody>
</table>
<h2 id="template">Page builder vs. template vs. custom theme</h2>
<p>These terms get mixed up. A WordPress <strong>theme</strong> controls how the whole site looks. A <strong>page builder</strong> is a plugin that works on top of a theme. A <strong>template</strong> usually means a ready-made design, either a premade theme or a layout you import into a builder.</p>
<table>
<thead><tr><th scope="col">Option</th><th scope="col">What it is</th><th scope="col">Good fit</th><th scope="col">Main limit</th></tr></thead>
<tbody>
<tr><td>Premade theme or template</td><td>A finished design you fill with your content</td><td>Small sites that need to launch quickly</td><td>The design isn't yours, and big changes can be awkward</td></tr>
<tr><td>Page builder</td><td>A visual editor for creating layouts</td><td>Teams that design new pages often</td><td>More code to load, and content tied to the builder</td></tr>
<tr><td>Custom theme</td><td>A theme coded from your own design</td><td>Brand sites meant to last for years</td><td>Higher upfront cost, and new section types need a developer</td></tr>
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
<h2 id="cost">Cost over the life of the site</h2>
<p>The upfront price is only part of the cost. Over several years, a site also pays for licences, plugin updates, speed fixes and the time editors spend working around limitations. Compare these when you get quotes:</p>
<ul>
<li><strong>Licences:</strong> many page builders and their add-on packs are sold as yearly subscriptions. A custom theme has no licence of its own, though ACF Pro does.</li>
<li><strong>Performance work:</strong> builder sites often need extra caching, script-delay or CSS-cleanup plugins to reach good Core Web Vitals. A custom theme needs less of that.</li>
<li><strong>Redesigns:</strong> content saved in builder layouts usually has to be rebuilt in a redesign. Content saved in ACF fields can often be kept and restyled.</li>
<li><strong>Editor time:</strong> structured fields are quicker to fill in than designing each page from scratch, which adds up on content-heavy sites.</li>
</ul>
<h2 id="middle">The middle ground: blocks built for your site</h2>
<p>You don't have to choose between rigid templates and total freedom. The WordPress block editor (Gutenberg) can be paired with custom blocks built for your design, for example with ACF blocks. Editors get a visual, drag-and-drop experience, but every block is coded to match the brand and load only what it needs. I compare the two ACF approaches in <a href="/blog/acf-blocks-vs-flexible-content/">ACF blocks vs. flexible content</a>.</p>
<h2 id="switching">Moving from a page builder to a custom theme</h2>
<p>If you already run a builder site and it's slow or hard to keep consistent, a move to a custom theme usually follows these steps:</p>
<ol>
<li><strong>Inventory:</strong> list every page template and repeated section on the current site.</li>
<li><strong>Design:</strong> refresh the design, or keep the current one as the reference. A new design made in Figma can go straight into a <a href="/services/figma-to-wordpress/">Figma to WordPress build</a>.</li>
<li><strong>Content model:</strong> turn repeated sections into ACF layouts or blocks.</li>
<li><strong>Build and migrate:</strong> build the theme on staging and move content into the new fields.</li>
<li><strong>Protect SEO:</strong> keep URLs, titles and headings, and redirect anything that changes.</li>
</ol>
<p>For the speed side of that work, see my <a href="/blog/wordpress-core-web-vitals-checklist/">WordPress Core Web Vitals checklist</a>.</p>
<p>I build both. Most of my projects are <a href="/services/custom-wordpress-theme-development/">custom WordPress themes</a>, and I also work with Elementor when a client prefers it.</p>
<h2 id="faq">FAQ</h2>
{faq_html(faq)}'''
posts.append(dict(path=p,title="Custom WordPress Theme vs Page Builder: Which to Choose?",
  desc="Custom WordPress theme or page builder like Elementor? Compare speed, editing, cost and maintenance, and see which one fits your site, budget and team.",
  eyebrow="Blog", h1="Custom WordPress theme vs. page builder.",
  lede="How they differ in speed, editing, cost and maintenance, and how to choose for your site.",
  body=art_section([("difference","The difference"),("comparison","Comparison"),("template","Builder vs template"),("performance","Performance"),("editing","Editing"),("when","When to choose each"),("cost","Cost over time"),("middle","The middle ground"),("switching","Switching"),("faq","FAQ")],inner),
  crumbs=[("/","Home"),("/blog/","Blog"),(p,"Custom theme vs page builder")],
  ld_nodes=article_ld(p,"Custom WordPress Theme vs Page Builder: Which to Choose?","Compare custom WordPress themes and page builders on speed, editing, cost and maintenance.",modified=UPD)+[faq_ld(SITE+p,faq)],
  og_type="article", meta_line=META+UPD_LINE,
  image_alt="Comparison chart of a custom WordPress theme and a page builder across code loaded, editing, new layouts, upfront cost and maintenance"))

# ---------- B ----------
p="/blog/acf-flexible-content-guide/"
B_REGISTER = r'''add_action( 'acf/init', function () {
  acf_add_local_field_group( array(
    'key'      => 'group_page_sections',
    'title'    => 'Page sections',
    'fields'   => array(
      array(
        'key'          => 'field_sections',
        'label'        => 'Sections',
        'name'         => 'sections',
        'type'         => 'flexible_content',
        'button_label' => 'Add section',
        'layouts'      => array(
          'layout_hero' => array(
            'key'        => 'layout_hero',
            'name'       => 'hero',
            'label'      => 'Hero',
            'display'    => 'block',
            'sub_fields' => array(
              array( 'key' => 'field_hero_heading', 'label' => 'Heading', 'name' => 'heading', 'type' => 'text' ),
              array( 'key' => 'field_hero_text', 'label' => 'Text', 'name' => 'text', 'type' => 'textarea' ),
              array( 'key' => 'field_hero_image', 'label' => 'Image', 'name' => 'image', 'type' => 'image', 'return_format' => 'id' ),
              array( 'key' => 'field_hero_button', 'label' => 'Button', 'name' => 'button', 'type' => 'link' ),
            ),
          ),
          // Add more layouts here: text_image, cards, faq, cta...
        ),
      ),
    ),
    'location' => array(
      array( array( 'param' => 'post_type', 'operator' => '==', 'value' => 'page' ) ),
    ),
  ) );
} );'''
B_HERO = r'''<?php
$heading = get_sub_field( 'heading' );
$text    = get_sub_field( 'text' );
$image   = get_sub_field( 'image' );  // Image ID
$button  = get_sub_field( 'button' ); // Link array: url, title, target
?>
<section class="section-hero">
  <h1><?php echo esc_html( $heading ); ?></h1>
  <?php if ( $text ) : ?>
    <p><?php echo esc_html( $text ); ?></p>
  <?php endif; ?>
  <?php if ( $image ) : ?>
    <?php echo wp_get_attachment_image( $image, 'large', false, array( 'loading' => 'eager', 'fetchpriority' => 'high' ) ); ?>
  <?php endif; ?>
  <?php if ( $button ) : ?>
    <a class="btn" href="<?php echo esc_url( $button['url'] ); ?>" target="<?php echo esc_attr( $button['target'] ?: '_self' ); ?>">
      <?php echo esc_html( $button['title'] ); ?>
    </a>
  <?php endif; ?>
</section>'''
B_CARDS = r'''<?php if ( have_rows( 'cards' ) ) : ?>
  <ul class="cards">
    <?php while ( have_rows( 'cards' ) ) : the_row(); ?>
      <li>
        <h3><?php echo esc_html( get_sub_field( 'title' ) ); ?></h3>
        <p><?php echo esc_html( get_sub_field( 'text' ) ); ?></p>
      </li>
    <?php endwhile; ?>
  </ul>
<?php endif; ?>'''
B_ASSETS = r'''add_action( 'wp_enqueue_scripts', function () {
  if ( ! is_singular() || ! function_exists( 'get_field' ) ) {
    return;
  }

  // false = raw value, so ACF doesn't format every sub-field just to read layout names.
  $rows = get_field( 'sections', get_queried_object_id(), false );
  if ( ! is_array( $rows ) ) {
    return;
  }

  foreach ( array_unique( array_column( $rows, 'acf_fc_layout' ) ) as $layout ) {
    $file = '/assets/css/sections/' . sanitize_file_name( $layout ) . '.css';
    if ( file_exists( get_theme_file_path( $file ) ) ) {
      wp_enqueue_style( 'section-' . $layout, get_theme_file_uri( $file ), array(), filemtime( get_theme_file_path( $file ) ) );
    }
  }
} );'''
B_TITLE = r'''add_filter( 'acf/fields/flexible_content/layout_title/name=sections', function ( $title, $field, $layout, $i ) {
  $heading = get_sub_field( 'heading' );
  return $heading ? $title . ': ' . esc_html( $heading ) : $title;
}, 10, 4 );'''
faq=[("Is ACF flexible content free?","No. Flexible Content is part of ACF Pro, the paid version of Advanced Custom Fields. The free version includes basic fields but not Flexible Content or Repeater."),
("Should I use flexible content or ACF blocks?","Use flexible content when you want a structured, form-based editor that keeps every page on-brand. Use ACF blocks when your editors prefer the Gutenberg block editor. The same section templates can often power both."),
("What happens if I rename a layout?","Each saved row stores its layout name, so renaming a layout's name (not just its label) can make existing rows stop rendering. Change the label freely, but treat the name as permanent once content exists."),
("Can I register flexible content fields in code?","Yes. Use acf_add_local_field_group() on the acf/init hook, as in the example above, or use ACF's Local JSON feature. Both keep your fields in version control.")]
inner='''<aside class="answer"><strong>Need flexible content built for your site?</strong> I set up ACF-powered themes for agencies and businesses. See <a href="/services/custom-wordpress-theme-development/">custom WordPress theme development</a> or <a href="mailto:lekecermjani@gmail.com">email me your project</a>.</aside>
<p class="answer">ACF flexible content is a field type in Advanced Custom Fields that lets editors build a page from a list of predefined layouts, such as a hero, a text block or a gallery, in any order. Developers design and code each layout once; editors then mix and reorder them without touching code.</p>
<h2 id="what">What is ACF flexible content?</h2>
<p><a href="https://www.advancedcustomfields.com/resources/flexible-content/" rel="noopener" target="_blank">Flexible Content</a> is an ACF Pro field. It holds a set of <strong>layouts</strong>, and each layout has its own sub-fields. On the edit screen, editors click "Add row", pick a layout and fill in its fields. The theme then renders each row with a matching template.</p>
<h2 id="compare">Flexible content vs. repeater vs. ACF blocks</h2>
<p>Use flexible content when editors build a page from different sections, a repeater when every row has the same fields, and ACF blocks when editors work in the block editor. All three need ACF PRO.</p>
<table>
<thead><tr><th scope="col">Question</th><th scope="col">Flexible content</th><th scope="col">Repeater</th><th scope="col">ACF blocks</th></tr></thead>
<tbody>
<tr><td>What a row is</td><td>One of several layouts, each with its own fields</td><td>The same set of fields every time</td><td>A block with its own fields</td></tr>
<tr><td>Good for</td><td>Page sections in any order</td><td>Team members, FAQs, logos, opening hours</td><td>Sections mixed with core blocks</td></tr>
<tr><td>Where editors work</td><td>Fields on the edit screen</td><td>Fields on the edit screen</td><td>The block editor, with a preview</td></tr>
<tr><td>Where data is saved</td><td>Post meta</td><td>Post meta</td><td>Post content by default</td></tr>
<tr><td>How you render it</td><td><code>have_rows()</code> with <code>get_row_layout()</code></td><td><code>have_rows()</code> with <code>get_sub_field()</code></td><td>A render template set in <code>block.json</code></td></tr>
</tbody>
</table>
<p>They also combine: a repeater inside a flexible content layout is a common way to build card grids. For a longer comparison, see <a href="/blog/acf-blocks-vs-flexible-content/">ACF blocks vs. flexible content</a>.</p>
<h2 id="plan">Plan your layouts first</h2>
<p>Before creating fields, list the sections that appear across the design and group similar ones. A marketing site might use layouts such as:</p>
<ul><li>Hero (heading, text, image, buttons)</li><li>Text and image (with an image-left or image-right option)</li><li>Card grid</li><li>Testimonials</li><li>FAQ</li><li>Call to action</li></ul>
<p>Fewer, well-designed layouts with a few options are easier to maintain than many near-duplicates. If you're starting from a design file, this list is also the first step of a <a href="/services/figma-to-wordpress/">Figma to WordPress build</a>.</p>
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
<h2 id="example">Complete example: register a hero layout in code</h2>
<p>Registering the field group in PHP keeps it in version control with your theme. Add this to your theme's <code>functions.php</code> or a small plugin:</p>
<pre><code>''' + esc(B_REGISTER) + '''</code></pre>
<p>Then create <code>template-parts/sections/hero.php</code> to render it. The file name matches the layout name, so the loop above finds it automatically:</p>
<pre><code>''' + esc(B_HERO) + '''</code></pre>
<p>The hero uses <code>fetchpriority="high"</code> and eager loading because it's usually the largest element above the fold, which helps Largest Contentful Paint. Images in lower sections can keep WordPress's default lazy loading.</p>
<h2 id="nested">Use a repeater inside a layout</h2>
<p>A card grid needs a list inside a section. Add a <strong>Repeater</strong> sub-field named <code>cards</code> to a layout named <code>cards</code>, with <code>title</code> and <code>text</code> sub-fields. Then loop over it in <code>template-parts/sections/cards.php</code>:</p>
<pre><code>''' + esc(B_CARDS) + '''</code></pre>
<p>The inner <code>have_rows()</code> reads from the current section, so you don't pass a post ID. Finish the inner loop before reading more fields from the section itself.</p>
<h2 id="assets">Load CSS only for the layouts on the page</h2>
<p>This looks up which layouts the current page uses and enqueues a matching stylesheet for each, for example <code>assets/css/sections/hero.css</code>:</p>
<pre><code>''' + esc(B_ASSETS) + '''</code></pre>
<h2 id="tips">Tips for editors and performance</h2>
<ul>
<li><strong>Name layouts the way editors talk.</strong> "Testimonials" beats "Quote slider v2".</li>
<li><strong>Customize row titles</strong> with the <code>acf/fields/flexible_content/layout_title</code> filter so collapsed rows on long pages are easy to scan:
<pre><code>''' + esc(B_TITLE) + '''</code></pre></li>
<li><strong>Load scripts per section too</strong>, so a slider script only loads on pages that use the slider.</li>
<li><strong>Keep heading levels consistent.</strong> Give the hero the page's only H1 and use H2s for section titles.</li>
<li><strong>Consider ACF blocks</strong> if your editors prefer Gutenberg. The same layouts can be registered as blocks.</li>
</ul>
<h2 id="mistakes">Common mistakes</h2>
<ul>
<li><strong>Using <code>get_field()</code> inside a row.</strong> Inside <code>have_rows()</code>, read values with <code>get_sub_field()</code>.</li>
<li><strong>Renaming layout names after launch.</strong> Saved rows reference the name, so change labels instead.</li>
<li><strong>Duplicate field keys.</strong> Every key in a code-registered group must be unique across the site.</li>
<li><strong>Unescaped output.</strong> Escape every value with <code>esc_html()</code>, <code>esc_url()</code> or <code>esc_attr()</code>, or allow safe HTML with <code>wp_kses_post()</code>.</li>
<li><strong>Too many near-identical layouts.</strong> Merge them and add a select field for the variation instead.</li>
</ul>
<h2 id="not-showing">Flexible content not showing? Check these first</h2>
<ul>
<li><strong>The field name doesn't match.</strong> <code>have_rows( 'sections' )</code> needs the field's name, not its label.</li>
<li><strong>The template file is missing.</strong> <code>get_template_part()</code> doesn't print an error when it can't find a file. A layout named <code>text_image</code> needs <code>text_image.php</code>, with the same underscore.</li>
<li><strong>The fields belong to another object.</strong> For an options page, pass the location: <code>have_rows( 'sections', 'option' )</code>. For another post, pass its ID.</li>
<li><strong>The page uses a different template.</strong> Confirm that the loop is in the template WordPress loads for that page.</li>
</ul>
<p>Need flexible content set up on your site? See <a href="/services/custom-wordpress-theme-development/">custom WordPress theme development</a>, or read how a <a href="/blog/custom-wordpress-theme-vs-page-builder/">custom theme compares with a page builder</a>.</p>
<h2 id="faq">FAQ</h2>
''' + faq_html(faq)
posts.append(dict(path=p,title="ACF Flexible Content Tutorial: Copy-Paste PHP Examples",
  desc="Set up ACF flexible content step by step, with PHP you can copy: the have_rows() loop, a hero layout, nested repeaters, per-section CSS and common fixes.",
  eyebrow="Blog", h1="ACF flexible content: a practical guide.",
  lede="How to plan, build and render editable page sections in WordPress with Advanced Custom Fields.",
  body=art_section([("what","What it is"),("compare","Vs. repeater and blocks"),("plan","Plan layouts"),("build","Build the field group"),("render","Render in your theme"),("example","Complete example"),("nested","Repeater in a layout"),("assets","Load CSS per layout"),("tips","Tips"),("mistakes","Common mistakes"),("not-showing","Not showing?"),("faq","FAQ")],inner),
  crumbs=[("/","Home"),("/blog/","Blog"),(p,"ACF flexible content guide")],
  ld_nodes=article_ld(p,"ACF Flexible Content Tutorial: Copy-Paste PHP Examples","How to plan, build, register and render ACF flexible content layouts in a WordPress theme.",modified="2026-12-09")+[faq_ld(SITE+p,faq),
   {"@type":"HowTo","@id":SITE+p+"#howto","name":"How to build an ACF flexible content field group","step":[
    {"@type":"HowToStep","position":1,"text":"Go to ACF, Field Groups and add a new group."},
    {"@type":"HowToStep","position":2,"text":"Add a Flexible Content field named sections."},
    {"@type":"HowToStep","position":3,"text":"Add one layout per section type with a clear label and short name."},
    {"@type":"HowToStep","position":4,"text":"Add sub-fields to each layout."},
    {"@type":"HowToStep","position":5,"text":"Set the location rule to the page templates that should use it."}]}],
  og_type="article", meta_line=META+' · Updated <time datetime="2026-12-09">December 9, 2026</time>',
  image_alt="Diagram of an ACF flexible content field: a page built from stacked hero, text and image, and call-to-action layouts"))

# ---------- C ----------
p="/blog/how-to-hire-a-web-developer-in-kosovo/"
faq=[("Do web developers in Kosovo work in English?","Many do, especially those who work with international clients. Ask for a short call and check written communication during the quote stage."),
("Can I pay a developer in Kosovo in euros?","Yes. Kosovo uses the euro, so invoices and payments are in euros. Confirm invoicing and tax details with your accountant."),
("Should I choose a freelancer or an agency?","A freelancer suits a clear, well-defined build where you want to work directly with the person writing the code. An agency suits projects that also need strategy, design, copywriting and ongoing marketing from one team."),
("Do I need a written contract with a freelance developer?","Yes. Even a short agreement that lists the scope, milestones, payments, revisions and ownership of the code prevents most disputes. Many developers have a standard agreement you can review and adjust."),
("How long does a website project take?","It depends on the number of templates, the features and how quickly content and feedback arrive. Ask each developer for a schedule with milestones, and plan your own review time into it."),
("What should I receive at the end of the project?","Admin access to WordPress, hosting and the domain, the theme code (ideally in a Git repository), a list of plugins and licences, and a short guide or walkthrough on editing the site.")]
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
<h2 id="brief">A simple brief template</h2>
<p>Copy this outline into an email and fill it in. It's enough for most developers to send a fixed quote:</p>
<ul>
<li><strong>About the business:</strong> what you do, who your customers are and where they are.</li>
<li><strong>Goal of the site:</strong> enquiries, sales, bookings, recruiting or information.</li>
<li><strong>Pages:</strong> a list of pages or templates, for example home, services, about, blog, contact.</li>
<li><strong>Design:</strong> a link to the Figma or Adobe XD file, or three sites you like and why.</li>
<li><strong>Features:</strong> store, forms, booking, languages, integrations with a CRM or other tools.</li>
<li><strong>Content:</strong> who writes the text and supplies the photos.</li>
<li><strong>Timing and budget:</strong> your launch date and a budget range.</li>
</ul>
<h2 id="red-flags">Red flags to watch for</h2>
<ul>
<li><strong>No written scope.</strong> A quote without a list of what's included leads to disputes later.</li>
<li><strong>Full payment upfront.</strong> Milestone payments protect both sides.</li>
<li><strong>Accounts in the developer's name.</strong> Hosting, domain and licences should be registered to you.</li>
<li><strong>No staging site.</strong> You should be able to review the work before it goes live.</li>
<li><strong>Portfolio you can't verify.</strong> Ask which parts of each project the developer built personally.</li>
<li><strong>Vague answers about support.</strong> Agree what happens if something breaks after launch.</li>
</ul>
<h2 id="quotes">How to compare quotes</h2>
<p>Quotes for the same brief can look very different. Put them side by side and compare what's actually included, not just the total:</p>
<table>
<thead><tr><th scope="col">Compare</th><th scope="col">What to look for</th></tr></thead>
<tbody>
<tr><td>Scope</td><td>Every page, template and feature from your brief is listed.</td></tr>
<tr><td>Approach</td><td>Custom theme, pre-built theme or page builder, and why.</td></tr>
<tr><td>Timeline</td><td>Dates for each milestone, including your review time.</td></tr>
<tr><td>Revisions</td><td>How many rounds are included, and what counts as a change of scope.</td></tr>
<tr><td>Content entry</td><td>Whether the developer adds your text and images or you do.</td></tr>
<tr><td>After launch</td><td>A support period, and the cost of updates and maintenance.</td></tr>
</tbody>
</table>
<p>If one quote is much lower than the others, ask what's missing. The difference is often content entry, testing, or support after launch.</p>
<h2 id="handover">What a good handover includes</h2>
<p>At launch, you should receive admin access to every account, the theme code, a list of plugins and licences with renewal dates, and a walkthrough of how to edit pages. A short written guide or screen recording is useful when new team members join later.</p>
<h2 id="remote">Hiring from abroad</h2>
<p>Since 2022 I've worked this way myself, as a developer in Prishtina on a remote US team, so the advice below comes from daily practice rather than theory.</p>
<p>If your company is outside Kosovo, practical details are simple: Kosovo uses Central European Time and the euro. Check overlap hours for calls, and agree on a project tool (for example Jira, Trello or Asana) and a Git repository from day one. For the wider case, read <a href="/blog/why-hire-a-web-developer-in-kosovo/">why hire a web developer in Kosovo</a>.</p>
<p>I'm a <a href="/wordpress-developer-kosovo/">WordPress developer in Kosovo</a> based in Prishtina. If you'd like a quote, <a href="mailto:lekecermjani@gmail.com">send me your brief</a>.</p>
<h2 id="faq">FAQ</h2>
{faq_html(faq)}'''
posts.append(dict(path=p,title="How to Hire a Web Developer in Kosovo: A Checklist",
  desc="A practical checklist for hiring a web developer in Kosovo: define scope, choose a platform, check portfolios, ask the right questions and agree on terms.",
  eyebrow="Blog", h1="How to hire a web developer in Kosovo.",
  lede="A practical checklist for businesses in Kosovo and companies hiring remotely.",
  body=art_section([("scope","Define your scope"),("platform","Choose the platform"),("portfolio","Check portfolios"),("questions","Questions to ask"),("agreement","Agree on terms"),("brief","Brief template"),("quotes","Compare quotes"),("red-flags","Red flags"),("handover","Handover"),("remote","Hiring from abroad"),("faq","FAQ")],inner),
  crumbs=[("/","Home"),("/blog/","Blog"),(p,"How to hire a web developer in Kosovo")],
  ld_nodes=article_ld(p,"How to Hire a Web Developer in Kosovo: A Checklist","A checklist for hiring a web developer in Kosovo.",modified=UPD)+[faq_ld(SITE+p,faq)],
  og_type="article", meta_line=META+UPD_LINE,
  image_alt="Five-step checklist for hiring a web developer in Kosovo: define scope, choose the platform, check portfolios, ask questions, agree on terms"))

# ---------- D ----------
p="/blog/why-hire-a-web-developer-in-kosovo/"
D_DATE, D_LABEL = "2026-12-09", "December 9, 2026"
faq=[("Is it worth hiring a web developer instead of using a website builder?",
 "For a simple one-page site, a builder can be enough. Once you need a custom design, a store, integrations, strong SEO or a site your team will grow for years, a developer usually saves time and money over the life of the site."),
("Do web developers in Kosovo work with clients abroad?",
 "Many do. Kosovo's developers regularly work with companies in Europe and the US, either directly or through agencies, using English and remote tools such as Git, Jira and Slack."),
("Which currency and time zone does Kosovo use?",
 "Kosovo uses the euro and Central European Time (CET, UTC+1, and CEST, UTC+2, in summer), the same as Berlin, Vienna and Rome."),
("Can a developer in Kosovo build a site in both Albanian and English?",
 "Yes. A bilingual developer can set up a multilingual WordPress site and check that the Albanian and English versions read naturally, which matters for businesses selling in Kosovo, Albania and the diaspora.")]
inner=f'''<p class="answer">Hiring a web developer in Kosovo gives you a custom, fast and search-friendly website built by someone in your own or a nearby time zone, invoiced in euros, and comfortable working in English and Albanian. For local businesses it means a partner who knows the market; for companies abroad it means experienced developers with good working-hour overlap and competitive rates.</p>
<h2 id="why-developer">Why hire a web developer at all?</h2>
<p>Website builders and ready-made templates are a fine start for a very simple site. But your website is often the first place a customer meets your business, and the limits of a template show quickly:</p>
<ul>
<li><strong>Speed.</strong> Templates ship code for features you never use. A developer builds only what your site needs, which makes it easier to pass Google's <a href="https://web.dev/articles/vitals" rel="noopener" target="_blank">Core Web Vitals</a>.</li>
<li><strong>Search visibility.</strong> Clean headings, schema markup, fast pages and a sensible URL structure are the technical base of SEO, and they're hard to retrofit later.</li>
<li><strong>Your brand, not a template's.</strong> A developer builds your design as it was drawn, instead of bending it to fit a theme.</li>
<li><strong>Features that fit your business.</strong> Online stores, booking, forms that feed your CRM, API integrations and AI-powered tools need real development work.</li>
<li><strong>Security and upkeep.</strong> Someone who knows the code can keep WordPress, plugins and PHP versions up to date and fix problems quickly.</li>
</ul>
<h2 id="benefits">8 benefits of hiring a web developer in Kosovo</h2>
<h3>1. Time-zone overlap with Europe and the US</h3>
<p>Kosovo runs on Central European Time, the same clock as Berlin, Vienna and Rome. European teams share a full working day, and US East Coast teams get several hours of overlap each morning their time.</p>
<h3>2. Simple payments in euros</h3>
<p>Kosovo uses the euro. Local businesses pay in their own currency, and clients in the eurozone avoid exchange fees and rate swings on every invoice.</p>
<h3>3. Competitive rates for experienced work</h3>
<p>Rates in Kosovo are often lower than in Western Europe or the US for developers with comparable experience. That lets you put budget into a custom build, extra features or ongoing support instead of settling for a template.</p>
<h3>4. Working in English and Albanian</h3>
<p>Developers who work with international clients write documentation, code comments and project updates in English. For businesses selling in Kosovo, Albania or to the Albanian-speaking diaspora, a developer who also speaks Albanian can build and check both language versions of the site.</p>
<h3>5. Experience with international remote teams</h3>
<p>Many developers in Kosovo already work with agencies and companies abroad, so a Git-based workflow, pull requests, Jira or Asana boards and video calls are routine rather than something to set up from scratch.</p>
<h3>6. Local knowledge for Kosovo businesses</h3>
<p>A local developer understands how customers in Kosovo search and buy, which payment and delivery options they expect, and how to present Albanian-language content. You can also meet in person in Prishtina when that's easier than a call.</p>
<h3>7. Modern skills beyond WordPress</h3>
<p>Kosovo's web developers work across PHP, JavaScript, React and REST APIs, as well as WordPress, WooCommerce and Shopify. That means one person or a small team can handle the site, the store and its integrations.</p>
<h3>8. A long-term partner, not a one-off project</h3>
<p>A website keeps changing after launch: new pages, campaigns, plugin updates and speed work. Hiring someone who stays available for maintenance keeps the site healthy and saves you briefing a new developer every time.</p>
<h2 id="experience">What I've seen from working both sides</h2>
<p>I started my career at two web agencies in Prishtina, BBROS from 2020 and then Frakton, building sites for local and international clients. Since March 2022 I've worked remotely as a web developer with a US team at Hennessey Digital, using Git, Jira and Agile sprints every day. Working on both sides taught me a few things that matter more than the benefits list above:</p>
<ul>
<li><strong>The overlap hours carry the project.</strong> With a US team, the short window when both sides are online is where questions get answered. Agreeing on that window early keeps work from waiting a full day.</li>
<li><strong>Written updates beat long calls.</strong> A clear ticket, a pull request with a short description and a staging link save more time than meetings.</li>
<li><strong>Local clients value being able to meet.</strong> For businesses in Kosovo, a meeting in Prishtina at the start often makes the brief clearer than a dozen emails.</li>
</ul>
<h2 id="compare">Freelance developer, agency or in-house?</h2>
<table>
<thead><tr><th scope="col">Option</th><th scope="col">Works best when</th></tr></thead>
<tbody>
<tr><td>Freelance developer</td><td>The scope is clear and you want to work directly with the person writing the code.</td></tr>
<tr><td>Agency</td><td>You also need strategy, design, copywriting and marketing from one team.</td></tr>
<tr><td>In-house developer</td><td>Your site or product changes every week and needs someone full time.</td></tr>
</tbody>
</table>
<p>Many businesses combine them, for example an agency for the brand and a freelance developer for the build and ongoing updates.</p>
<h2 id="when">When a developer may not be what you need</h2>
<p>If you need a single landing page for a short campaign and have no plans to grow it, a hosted builder may be the quicker, cheaper option. A developer makes the most sense when the site is central to how you win customers, needs features a template can't offer, or has to perform well in search for years.</p>
<h2 id="next">What to do next</h2>
<p>Before you contact anyone, write a short brief: the pages you need, whether you have a design, the features you want, and your deadline. My <a href="/blog/how-to-hire-a-web-developer-in-kosovo/">checklist for hiring a web developer in Kosovo</a> walks through the questions to ask and what to agree in writing.</p>
<p>I'm a <a href="/">web developer in Prishtina</a> building custom websites, <a href="/wordpress-developer-kosovo/">WordPress sites</a> and <a href="/services/woocommerce-development/">WooCommerce stores</a> for businesses in Kosovo and teams abroad. If you'd like a quote, <a href="mailto:lekecermjani@gmail.com">send me your brief</a>.</p>
<h2 id="faq">FAQ</h2>
{faq_html(faq)}'''
posts.insert(0, dict(path=p,title="Why Hire a Web Developer in Kosovo? 8 Business Benefits",
  desc="Why hire a web developer, and why in Kosovo? Time-zone overlap, euro invoicing, English and Albanian, competitive rates and more, explained for businesses.",
  eyebrow="Blog", h1="Why hire a web developer in Kosovo.",
  lede="What a professional developer adds over a template, and the benefits of working with one in Kosovo, for local businesses and companies abroad.",
  body=art_section([("why-developer","Why hire a developer"),("benefits","8 benefits"),("experience","My experience"),("compare","Freelancer, agency or in-house"),("when","When you may not need one"),("next","What to do next"),("faq","FAQ")],inner),
  crumbs=[("/","Home"),("/blog/","Blog"),(p,"Why hire a web developer in Kosovo")],
  ld_nodes=article_ld(p,"Why Hire a Web Developer in Kosovo? 8 Business Benefits","The benefits of hiring a web developer, and of working with one based in Kosovo.",date=D_DATE,modified=UPD)+[faq_ld(SITE+p,faq)],
  og_type="article", meta_line=f'By <a href="/" style="color:inherit">Leke Cermjani</a> · Published <time datetime="{D_DATE}">{D_LABEL}</time>'+UPD_LINE,
  image_alt="Eight benefits of hiring a web developer in Kosovo, from time-zone overlap and euro invoicing to English and Albanian"))

# ---------- E: Core Web Vitals checklist ----------
p="/blog/wordpress-core-web-vitals-checklist/"
NEW_META=f'By <a href="/" style="color:inherit">Leke Cermjani</a> · Published <time datetime="{UPD}">{UPD_LABEL}</time>'
faq=[("What are good Core Web Vitals scores?","Google considers a page good when Largest Contentful Paint is 2.5 seconds or less, Interaction to Next Paint is 200 milliseconds or less, and Cumulative Layout Shift is 0.1 or less, measured at the 75th percentile of real visits."),
("Why is my PageSpeed score different every time I test?","The score at the top of PageSpeed Insights comes from a single lab test, which varies with network and server conditions. The field data section, based on real Chrome users, is more stable and is what Core Web Vitals assessments use."),
("Do I need a caching plugin?","Most WordPress sites benefit from page caching, either from the host or from a plugin. Use one caching layer, not several, and test that logged-in pages, carts and forms still work."),
("Will a faster site rank higher?","Core Web Vitals are one of many signals Google uses, and content relevance matters more. A faster site still helps visitors stay, read and convert, so it's worth the work either way.")]
inner=f'''<p class="answer">To pass Core Web Vitals on WordPress, make the largest image or heading load fast (LCP), keep JavaScript light so taps and clicks respond quickly (INP), and reserve space for images, fonts and embeds so nothing jumps (CLS). Most fixes happen in the theme: image sizes, font loading, script loading and fewer plugins.</p>
<h2 id="what">What Core Web Vitals measure</h2>
<p><a href="https://web.dev/articles/vitals" rel="noopener" target="_blank">Core Web Vitals</a> are three metrics Google uses to describe page experience. Each has a "good" threshold, measured at the 75th percentile of real page loads:</p>
<table>
<thead><tr><th scope="col">Metric</th><th scope="col">What it measures</th><th scope="col">Good</th></tr></thead>
<tbody>
<tr><td>Largest Contentful Paint (LCP)</td><td>How long the main image or text block takes to appear</td><td>2.5 s or less</td></tr>
<tr><td>Interaction to Next Paint (INP)</td><td>How quickly the page responds to clicks, taps and key presses</td><td>200 ms or less</td></tr>
<tr><td>Cumulative Layout Shift (CLS)</td><td>How much visible content moves while the page loads</td><td>0.1 or less</td></tr>
</tbody>
</table>
<p>INP replaced First Input Delay (FID) as a Core Web Vital in March 2024, so older guides that mention FID are out of date.</p>
<h2 id="measure">Measure before you change anything</h2>
<ol>
<li>Run your key templates (home, a service page, a blog post, a product page) through <a href="https://pagespeed.web.dev/" rel="noopener" target="_blank">PageSpeed Insights</a>.</li>
<li>Read the field data first. It shows what real visitors experience. The lab score below it is a single test and is best used for debugging.</li>
<li>Check the Core Web Vitals report in Google Search Console to see which groups of URLs fail and on which metric.</li>
<li>Write down the numbers per template, so you can prove each change helped.</li>
</ol>
<h2 id="lcp">Fix Largest Contentful Paint (LCP)</h2>
<ul>
<li><strong>Find the LCP element.</strong> PageSpeed Insights names it. On most WordPress sites it's the hero image or the H1.</li>
<li><strong>Don't lazy-load it.</strong> Lazy-loading the hero image delays it. Add <code>fetchpriority="high"</code> to the LCP image and keep <code>loading="lazy"</code> for images further down.</li>
<li><strong>Serve the right size.</strong> Use <code>wp_get_attachment_image()</code> so WordPress outputs <code>srcset</code> and <code>sizes</code>, and register image sizes that match your layout.</li>
<li><strong>Use modern formats.</strong> WebP or AVIF images are usually much smaller than JPEG or PNG at the same quality.</li>
<li><strong>Self-host and preload fonts.</strong> If the LCP element is text, a slow web font delays it. Host fonts on your own domain, preload the main file and use <code>font-display: swap</code>.</li>
<li><strong>Speed up the server.</strong> Page caching, a current PHP version and a CDN cut the time before the browser receives any HTML.</li>
</ul>
<h2 id="inp">Fix Interaction to Next Paint (INP)</h2>
<ul>
<li><strong>Audit plugins.</strong> Each plugin can add scripts to every page. Remove ones you don't use and load others only on the pages that need them.</li>
<li><strong>Defer non-critical JavaScript.</strong> Load scripts with <code>defer</code> and avoid large libraries for small effects.</li>
<li><strong>Limit third-party tags.</strong> Chat widgets, heat maps and ad scripts often cause the worst delays. Keep only the ones you use.</li>
<li><strong>Keep event handlers short.</strong> Break long tasks into smaller pieces so the browser can respond between them.</li>
</ul>
<h2 id="cls">Fix Cumulative Layout Shift (CLS)</h2>
<ul>
<li><strong>Set image dimensions.</strong> Always output <code>width</code> and <code>height</code> attributes so the browser reserves space.</li>
<li><strong>Reserve space for embeds and ads.</strong> Give iframes, videos and ad slots a fixed aspect ratio.</li>
<li><strong>Load fonts carefully.</strong> Preloading the main font and using similar fallback fonts reduces text reflow.</li>
<li><strong>Avoid inserting content above existing content.</strong> Cookie banners and notices should overlay the page or sit in reserved space.</li>
</ul>
<h2 id="core">What WordPress core already does for you</h2>
<p>Recent WordPress versions handle part of this list automatically, so check what your theme might be undoing:</p>
<ul>
<li><strong>Native lazy-loading.</strong> Since WordPress 5.5, images output by core functions get <code>loading="lazy"</code>, and later versions skip it for images likely to be above the fold.</li>
<li><strong>Automatic fetch priority.</strong> Since WordPress 6.3, core adds <code>fetchpriority="high"</code> to the image it judges most likely to be the LCP element.</li>
<li><strong>Script loading strategies.</strong> Since WordPress 6.3, <code>wp_enqueue_script()</code> accepts a <code>strategy</code> of <code>defer</code> or <code>async</code>, so themes no longer need filters to defer scripts.</li>
<li><strong>Responsive images.</strong> Images inserted through the media library get <code>srcset</code> and <code>sizes</code> automatically.</li>
</ul>
<p>Themes that print images with hard-coded <code>&lt;img&gt;</code> tags, or that load every script in the header, miss these benefits. Using core functions gets them for free.</p>
<h2 id="theme">Theme-level habits that keep scores good</h2>
<p>Speed is easier to keep than to fix later. In my <a href="/services/custom-wordpress-theme-development/">custom WordPress themes</a> I load CSS and JavaScript only for the blocks used on a page, keep the HTML shallow, and test every template on a mid-range phone before launch. Page builders can pass Core Web Vitals too, but they start with more code to remove, as I explain in <a href="/blog/custom-wordpress-theme-vs-page-builder/">custom theme vs. page builder</a>.</p>
<h2 id="checklist">Quick checklist</h2>
<ol>
<li>LCP image is not lazy-loaded and has <code>fetchpriority="high"</code>.</li>
<li>Images use <code>srcset</code>, modern formats and explicit dimensions.</li>
<li>Fonts are self-hosted, preloaded and use <code>font-display: swap</code>.</li>
<li>Unused plugins and third-party scripts are removed.</li>
<li>Scripts load with <code>defer</code>, and only on pages that use them.</li>
<li>Page caching, a current PHP version and a CDN are in place.</li>
<li>Field data in PageSpeed Insights and Search Console is checked after each change.</li>
</ol>
<p>If your WordPress site is failing Core Web Vitals and you'd like help, <a href="mailto:lekecermjani@gmail.com">send me the URL</a>.</p>
<h2 id="faq">FAQ</h2>
{faq_html(faq)}'''
posts.insert(0, dict(path=p,title="WordPress Core Web Vitals Checklist: Fix LCP, INP, CLS",
  desc="A practical WordPress checklist to pass Core Web Vitals: how to measure, then fix LCP, INP and CLS with image, font, script and plugin changes in your theme.",
  eyebrow="Blog", h1="WordPress Core Web Vitals checklist.",
  lede="How to measure and fix LCP, INP and CLS on a WordPress site, step by step.",
  body=art_section([("what","What they measure"),("measure","Measure first"),("lcp","Fix LCP"),("inp","Fix INP"),("cls","Fix CLS"),("core","What core does"),("theme","Theme habits"),("checklist","Checklist"),("faq","FAQ")],inner),
  crumbs=[("/","Home"),("/blog/","Blog"),(p,"WordPress Core Web Vitals checklist")],
  ld_nodes=article_ld(p,"WordPress Core Web Vitals Checklist: Fix LCP, INP, CLS","How to measure and fix Largest Contentful Paint, Interaction to Next Paint and Cumulative Layout Shift on WordPress.",date=UPD)+[faq_ld(SITE+p,faq)],
  og_type="article", meta_line=NEW_META,
  image_alt="Core Web Vitals thresholds: Largest Contentful Paint 2.5 seconds or less, Interaction to Next Paint 200 milliseconds or less, Cumulative Layout Shift 0.1 or less"))

# ---------- F: ACF blocks vs flexible content ----------
p="/blog/acf-blocks-vs-flexible-content/"
faq=[("Do ACF blocks need ACF Pro?","Yes. ACF Blocks are an ACF Pro feature, like Flexible Content and Repeater fields."),
("Can I use ACF blocks and flexible content on the same site?","Yes. Some sites use flexible content for structured templates such as service pages and ACF blocks for blog posts and landing pages. Keep each section's markup in a shared template part so both can reuse it."),
("Can I convert flexible content layouts into ACF blocks later?","Yes, but the saved content needs migrating, because flexible content values are stored as post meta and block content is stored with the post. Plan a script to move existing pages, or rebuild them on staging."),
("Are ACF blocks slower than core blocks on the front end?","Not by themselves. ACF blocks render on the server with PHP, so visitors receive ordinary HTML. Front-end speed depends on the template markup and on which CSS and JavaScript each block loads."),
("Which is better for SEO?","Neither has an SEO advantage on its own. Both output whatever HTML your templates render, so headings, image markup and page speed depend on how the theme is built.")]
inner=f'''<p class="answer">Use ACF flexible content when you want a structured, form-based editor that keeps every page on-brand and is quick to fill in. Use ACF blocks when editors want to work visually in the WordPress block editor (Gutenberg) and mix custom blocks with core blocks. Both need ACF Pro, and both can share the same section templates.</p>
<h2 id="what">What each one is</h2>
<p><strong>Flexible content</strong> is an ACF field type. You define a set of layouts (hero, text and image, testimonials, call to action), and editors add, fill in and reorder them in a panel below the title. The theme loops through the rows and renders a template for each one. My <a href="/blog/acf-flexible-content-guide/">ACF flexible content guide</a> covers the setup in detail.</p>
<p><strong>ACF blocks</strong> are custom blocks for the WordPress block editor, built with PHP templates instead of React. Each block has its own ACF fields, and editors insert it like any other block, with a live preview on the canvas.</p>
<p>A third option is a native block written in JavaScript and React with the WordPress block API. It gives the most control over the editing experience, but it takes more development time and a JavaScript build step. For most marketing and business sites, ACF blocks reach the same result with PHP skills a WordPress theme developer already has.</p>
<h2 id="compare">Side-by-side comparison</h2>
<table>
<thead><tr><th scope="col">Aspect</th><th scope="col">Flexible content</th><th scope="col">ACF blocks</th></tr></thead>
<tbody>
<tr><td>Editor</td><td>Form fields in a panel under the title</td><td>Visual blocks in the block editor canvas</td></tr>
<tr><td>Preview while editing</td><td>No, editors preview the page separately</td><td>Yes, blocks render on the canvas</td></tr>
<tr><td>Mixing with core blocks</td><td>No, only your layouts</td><td>Yes, alongside paragraphs, images and other blocks</td></tr>
<tr><td>Where values are saved</td><td>Post meta</td><td>With the block in the post content by default</td></tr>
<tr><td>Design consistency</td><td>Very high, editors only fill in fields</td><td>High, but editors can combine blocks more freely</td></tr>
<tr><td>Best for</td><td>Structured templates and content-heavy sites</td><td>Landing pages, blog posts and visual editors</td></tr>
</tbody>
</table>
<h2 id="register">Registering an ACF block</h2>
<p>Since ACF 6.0, blocks are registered with a standard <code>block.json</code> file. Create a folder in your theme, for example <code>blocks/testimonial/</code>, and add:</p>
<pre><code>{{
  "name": "acf/testimonial",
  "title": "Testimonial",
  "category": "formatting",
  "icon": "format-quote",
  "acf": {{
    "mode": "preview",
    "renderTemplate": "render.php"
  }},
  "supports": {{ "anchor": true }}
}}</code></pre>
<p>Then register it on <code>init</code> and create a field group whose location rule is "Block is equal to Testimonial":</p>
<pre><code>add_action( 'init', function () {{
    register_block_type( get_template_directory() . '/blocks/testimonial' );
}} );</code></pre>
<p>In <code>render.php</code>, read fields with <code>get_field()</code> as you would in any template. To share markup with a flexible content layout, call the same template part from both places and pass the field values as arguments.</p>
<h2 id="choose">How to choose</h2>
<h3>Choose flexible content when</h3>
<ul>
<li>Pages follow a clear set of section types, such as service or location pages.</li>
<li>Editors value speed and consistency over visual freedom.</li>
<li>The site uses the classic editor or disables the block editor for some post types.</li>
</ul>
<h3>Choose ACF blocks when</h3>
<ul>
<li>Editors want to see the page as they build it.</li>
<li>Pages mix custom sections with ordinary text, images and embeds.</li>
<li>You're building a block theme or want to follow the direction of WordPress core.</li>
</ul>
<h2 id="hybrid">A practical hybrid setup</h2>
<p>On many sites the best answer is both. A common setup I use:</p>
<ul>
<li><strong>Structured post types</strong> (services, locations, team members) use flexible content or plain ACF fields, so every page follows the same pattern.</li>
<li><strong>Blog posts and landing pages</strong> use the block editor with a small set of ACF blocks: a call to action, a testimonial, an FAQ and a comparison table.</li>
<li><strong>Shared templates.</strong> Each section's HTML lives in one template part, for example <code>template-parts/sections/cta.php</code>, and both the flexible content loop and the block's <code>render.php</code> call it.</li>
</ul>
<p>This keeps the design consistent while giving writers the freedom they expect in the block editor.</p>
<h2 id="editor">Making either option easy for editors</h2>
<ul>
<li><strong>Name things in plain language.</strong> "Image and text, image on the left" is clearer than "Media split A".</li>
<li><strong>Add instructions to fields.</strong> A short note on image size or character count saves support requests later.</li>
<li><strong>Use sensible defaults.</strong> Pre-fill button text, alignment and background so a new section looks right straight away.</li>
<li><strong>Lock what shouldn't move.</strong> The block editor supports block locking and post type templates, so required sections can't be removed by accident.</li>
<li><strong>Give block previews.</strong> An example preview in <code>block.json</code> helps editors pick the right block from the inserter.</li>
</ul>
<h2 id="mistakes">Common mistakes</h2>
<ul>
<li><strong>Duplicating markup.</strong> Keep one template per section and reuse it, instead of writing the HTML twice.</li>
<li><strong>Too many options.</strong> Every colour and spacing toggle is a way to drift off-brand. Offer only the choices the design needs.</li>
<li><strong>Loading assets everywhere.</strong> Enqueue each block's CSS and JavaScript only when the block is on the page, which also helps <a href="/blog/wordpress-core-web-vitals-checklist/">Core Web Vitals</a>.</li>
<li><strong>Renaming saved names.</strong> Changing a layout name or block name after content exists breaks the saved content.</li>
</ul>
<p>I build both approaches in <a href="/services/custom-wordpress-theme-development/">custom WordPress themes</a>, often from a <a href="/services/figma-to-wordpress/">Figma or Adobe XD design</a>. If you're not sure which fits your team, <a href="mailto:lekecermjani@gmail.com">send me a short brief</a>.</p>
<h2 id="faq">FAQ</h2>
{faq_html(faq)}'''
posts.insert(0, dict(path=p,title="ACF Blocks vs Flexible Content: Which Should You Use?",
  desc="ACF blocks or ACF flexible content? Compare editing, previews, data storage and design control, with a block.json example and advice on when to use each.",
  eyebrow="Blog", h1="ACF blocks vs. flexible content.",
  lede="Two ways to give editors custom sections in WordPress, and how to choose between them.",
  body=art_section([("what","What each one is"),("compare","Comparison"),("register","Register a block"),("choose","How to choose"),("hybrid","Hybrid setup"),("editor","Editor tips"),("mistakes","Common mistakes"),("faq","FAQ")],inner),
  crumbs=[("/","Home"),("/blog/","Blog"),(p,"ACF blocks vs flexible content")],
  ld_nodes=article_ld(p,"ACF Blocks vs Flexible Content: Which Should You Use?","A comparison of ACF blocks and ACF flexible content for WordPress themes, with a block.json example.",date=UPD)+[faq_ld(SITE+p,faq)],
  og_type="article", meta_line=NEW_META,
  image_alt="Comparison of ACF flexible content and ACF blocks: form-based editor versus visual blocks in the WordPress block editor"))

# ---------- G: WooCommerce checkout customization ----------
p="/blog/woocommerce-checkout-customization/"
faq=[("Is the WooCommerce checkout a block or a shortcode?","It can be either. New stores use the Checkout block by default, while many older stores still use the classic shortcode checkout. Open the Checkout page in the editor: a Checkout block means the block version, and a shortcode means the classic one."),
("Can I remove the company and address line 2 fields?","Yes. In the block checkout you can hide optional fields in the Checkout block settings. In the classic checkout, unset them with the woocommerce_checkout_fields filter in your theme or a small plugin."),
("Will customizing the checkout break when WooCommerce updates?","Filters and documented APIs are the safest route and rarely break. Template overrides need checking after major updates, and WooCommerce lists outdated overrides under WooCommerce, Status."),
("How many checkout fields should a store have?","As few as the business needs to take payment and deliver the order. Review each field and remove or make optional anything that isn't used in fulfilment."),
("Should I switch from the classic checkout to the Checkout block?","If your payment gateways and checkout extensions support the block, it's usually worth testing on staging. If a key extension only works with the classic checkout, stay on the shortcode until it's supported.")]
inner=f'''<p class="answer">To customize the WooCommerce checkout, first check whether your store uses the Checkout block or the classic shortcode checkout. Block checkouts are edited in the block editor and extended with WooCommerce's block APIs; classic checkouts are customized with PHP filters, hooks and template overrides in your theme. Keep fields to a minimum, style it to match your brand, and test every payment method.</p>
<h2 id="which">Block checkout or classic checkout?</h2>
<p>WooCommerce has two checkout implementations, and how you customize it depends on which one your store uses:</p>
<table>
<thead><tr><th scope="col">Aspect</th><th scope="col">Checkout block</th><th scope="col">Classic (shortcode) checkout</th></tr></thead>
<tbody>
<tr><td>How to spot it</td><td>Checkout page contains a Checkout block</td><td>Checkout page contains <code>[woocommerce_checkout]</code></td></tr>
<tr><td>Layout changes</td><td>In the block editor, per inner block</td><td>Template overrides and CSS</td></tr>
<tr><td>Field changes</td><td>Block settings and WooCommerce's block APIs</td><td><code>woocommerce_checkout_fields</code> filter</td></tr>
<tr><td>Classic PHP hooks</td><td>Most don't run inside the block</td><td>Fully supported</td></tr>
<tr><td>Default for</td><td>New stores in recent WooCommerce versions</td><td>Many older and long-running stores</td></tr>
</tbody>
</table>
<p>Before changing anything, check that your payment gateways and checkout extensions support the version you use. The <a href="https://woocommerce.com/documentation/woocommerce/" rel="noopener" target="_blank">WooCommerce documentation</a> and each extension's documentation list block compatibility.</p>
<h2 id="fields">Reduce the number of fields</h2>
<p>Every extra field is one more reason to stop. Start by asking which fields the business really needs to fulfil an order:</p>
<ul>
<li><strong>Company name and address line 2:</strong> optional for most consumer stores, and often safe to hide.</li>
<li><strong>Phone number:</strong> keep it if couriers need it, otherwise make it optional.</li>
<li><strong>Account creation:</strong> allow guest checkout under WooCommerce, Settings, Accounts &amp; Privacy, and offer an account after the order instead.</li>
<li><strong>Order notes:</strong> hide them unless customers genuinely use them.</li>
</ul>
<p>In the block checkout, many of these are toggles in the Checkout block's settings. In the classic checkout, use a filter in your theme or a small plugin:</p>
<pre><code>add_filter( 'woocommerce_checkout_fields', function ( $fields ) {{
    unset( $fields['billing']['billing_company'] );
    unset( $fields['billing']['billing_address_2'] );
    $fields['billing']['billing_phone']['required'] = false;
    return $fields;
}} );</code></pre>
<h2 id="custom-fields">Add a custom field the right way</h2>
<p>Sometimes you need extra information, such as a delivery date, a VAT number or a gift message. How you add it depends on the checkout type:</p>
<ul>
<li><strong>Classic checkout:</strong> add the field with the <code>woocommerce_checkout_fields</code> filter or a hook such as <code>woocommerce_after_order_notes</code>, validate it on <code>woocommerce_checkout_process</code>, and save it to the order when it's created.</li>
<li><strong>Checkout block:</strong> recent WooCommerce versions provide an additional checkout fields API, <code>woocommerce_register_additional_checkout_field()</code>, which adds fields to the block and saves them with the order.</li>
</ul>
<p>Whichever route you use, show the value in the order admin screen and in the order emails, so the team that fulfils the order actually sees it.</p>
<h2 id="design">Match the checkout to your brand</h2>
<p>The checkout is where trust matters most, so it should look like the rest of the site rather than a default template:</p>
<ul>
<li>Use the same fonts, colours and button styles as the product pages.</li>
<li>Show a clear order summary with product images, quantities and totals.</li>
<li>Place delivery costs and times before the payment step, not after.</li>
<li>Keep the header simple so customers aren't pulled away from the order.</li>
<li>Show accepted payment methods and the returns policy near the payment button.</li>
</ul>
<p>For the classic checkout, copy templates from <code>plugins/woocommerce/templates/checkout/</code> into <code>your-theme/woocommerce/checkout/</code> and edit the copies, never the plugin files. Override only the templates you need, because each override has to be checked after WooCommerce updates.</p>
<h2 id="mobile">Design for mobile first</h2>
<p>Many shoppers finish their order on a phone, so check the checkout at small widths before anything else:</p>
<ul>
<li>Use the right input types so phones show the correct keyboard for email, phone and postcode fields.</li>
<li>Turn on browser autofill by keeping WooCommerce's standard field names and autocomplete attributes.</li>
<li>Make buttons and radio options large enough to tap, with clear spacing between payment methods.</li>
<li>Keep the order total and the place-order button easy to find without long scrolling.</li>
<li>Offer express payment options such as Apple Pay or Google Pay if your payment gateway supports them.</li>
</ul>
<h2 id="speed">Keep the checkout fast</h2>
<p>A slow checkout costs orders. Load marketing scripts, chat widgets and sliders only where they're needed, not on cart and checkout pages. Make sure page caching excludes cart, checkout and account pages, and test on a mid-range phone over mobile data. My <a href="/blog/wordpress-core-web-vitals-checklist/">WordPress Core Web Vitals checklist</a> covers the theme side in more detail.</p>
<h2 id="testing">Test before every launch</h2>
<ol>
<li>Place test orders with every payment method in the gateway's test mode.</li>
<li>Test as a guest, a new customer and a returning customer.</li>
<li>Try a coupon, a free-shipping threshold and a failed payment.</li>
<li>Check order emails for the customer and the store owner.</li>
<li>Repeat on desktop and mobile, and in at least two browsers.</li>
</ol>
<p>I build checkout changes as part of <a href="/services/woocommerce-development/">WooCommerce development</a> projects, on <a href="/services/custom-wordpress-theme-development/">custom WordPress themes</a>. If your checkout needs work, <a href="mailto:lekecermjani@gmail.com">send me the store URL</a>.</p>
<h2 id="faq">FAQ</h2>
{faq_html(faq)}'''
posts.insert(0, dict(path=p,title="WooCommerce Checkout Customization: A Practical Guide",
  desc="How to customize the WooCommerce checkout: block vs classic checkout, removing fields, adding custom fields, matching your brand, speed and testing.",
  eyebrow="Blog", h1="WooCommerce checkout customization.",
  lede="How to simplify, extend and brand the WooCommerce checkout, for both the Checkout block and the classic checkout.",
  body=art_section([("which","Block or classic"),("fields","Reduce fields"),("custom-fields","Custom fields"),("design","Match your brand"),("mobile","Mobile first"),("speed","Keep it fast"),("testing","Testing"),("faq","FAQ")],inner),
  crumbs=[("/","Home"),("/blog/","Blog"),(p,"WooCommerce checkout customization")],
  ld_nodes=article_ld(p,"WooCommerce Checkout Customization: A Practical Guide","How to simplify, extend and brand the WooCommerce checkout for the Checkout block and the classic checkout.",date=UPD)+[faq_ld(SITE+p,faq)],
  og_type="article", meta_line=NEW_META,
  image_alt="WooCommerce checkout customization: Checkout block compared with the classic shortcode checkout for layout, fields and PHP hooks"))

# ---------- H: Figma to WordPress handoff checklist ----------
p="/blog/figma-to-wordpress-handoff-checklist/"
faq=[("Do I need desktop, tablet and mobile designs?","Desktop and mobile are the minimum. A tablet frame helps for complex layouts, but a developer can usually adapt tablet from the other two if the design uses auto layout and consistent spacing."),
("Can a developer work from a Figma file without Dev Mode?","Yes. View access to the file is enough to inspect spacing, colours and text styles, and to export assets. Dev Mode adds extra inspection tools, but it isn't required."),
("Should I send fonts with the design?","Send the font names and confirm the web licence. Google Fonts can be self-hosted freely; commercial fonts need a web licence that covers the expected traffic."),
("How detailed should the design be for a WordPress build?","Detailed enough that every template and repeated section is shown once at each breakpoint, with real content and interactive states. You don't need a frame for every single page, only for every distinct template."),
("Can the developer suggest changes to the design?","A good developer will flag anything that's hard to build, slow to load or hard for editors to manage, and suggest an alternative. Agree up front that these notes go back to the designer before anything changes."),
("What if my design changes during the build?","Small changes are normal. Agree on how changes are requested, for example comments in Figma, and keep a version history so both sides know which frame is current.")]
inner=f'''<p class="answer">A Figma file is ready for WordPress development when every page template has desktop and mobile frames, repeated sections are built as components, colours and text styles are defined as styles or variables, and real content, states and assets are included. A clean handoff gets you a more accurate build, a firmer quote and fewer revision rounds.</p>
<h2 id="why">Why the handoff matters</h2>
<p>A developer turns each Figma frame into theme templates and each repeated section into an editable block or ACF layout. When the file is organized, that mapping is straightforward. When it isn't, the developer has to guess: is this the same button as the one on the home page? Which of these four greys is the real one? Guesses turn into revisions.</p>
<h2 id="structure">1. Structure the file</h2>
<ul>
<li><strong>One page per template:</strong> home, service, blog post, contact and so on, with clear names.</li>
<li><strong>Frames per breakpoint:</strong> at least desktop and mobile, named consistently, for example "Service / Desktop".</li>
<li><strong>A components page:</strong> buttons, cards, forms, header, footer and every repeated section.</li>
<li><strong>Remove old explorations,</strong> or move them to a clearly labelled archive page.</li>
</ul>
<h2 id="styles">2. Define styles and variables</h2>
<p>Colours, text styles, spacing and corner radii should come from defined styles or variables, not values typed by hand. They map directly to CSS custom properties in the theme:</p>
<pre><code>:root {{
  --color-green: #0B3D2E;
  --color-gold: #D4AF37;
  --font-serif: "Playfair Display", Georgia, serif;
  --space-4: 1rem;
  --radius-card: 22px;
}}</code></pre>
<p>A short type scale (for example H1, H2, H3, body, small) is easier to build and keep consistent than a dozen near-identical sizes.</p>
<h2 id="components">3. Build sections as components</h2>
<p>Each repeated section, such as a hero, a text and image block, a testimonial or a call to action, should be a component with variants for its options. In WordPress, each of these usually becomes one <a href="/blog/acf-flexible-content-guide/">ACF flexible content layout</a> or one <a href="/blog/acf-blocks-vs-flexible-content/">ACF block</a>. Use auto layout so the developer can see how spacing behaves when text gets longer or shorter.</p>
<h2 id="content">4. Use real content</h2>
<ul>
<li>Real headings and paragraph lengths, so layouts are tested with realistic text.</li>
<li>Long names, long buttons and empty states, for example a blog category with no posts.</li>
<li>Translations if the site is multilingual, since some languages run longer than English.</li>
</ul>
<h2 id="states">5. Show states and interactions</h2>
<p>Static frames don't show behaviour. Include hover and focus states for buttons and links, the open mobile menu, form errors and success messages, and any accordions, tabs or sliders. A short note or prototype link is enough for animations.</p>
<h2 id="assets">6. Prepare assets and fonts</h2>
<ul>
<li>Mark icons and logos for export as SVG.</li>
<li>Provide photos at full resolution; the theme generates the smaller sizes.</li>
<li>List the fonts and confirm their web licences. Google Fonts can be self-hosted; commercial fonts need a web licence.</li>
<li>Include the favicon and the image used when pages are shared on social media.</li>
</ul>
<h2 id="problems">Common handoff problems</h2>
<table>
<thead><tr><th scope="col">Problem</th><th scope="col">What it causes</th><th scope="col">Fix</th></tr></thead>
<tbody>
<tr><td>Detached instances</td><td>Sections that look identical but differ by a few pixels</td><td>Reset to the main component or create a proper variant</td></tr>
<tr><td>Hand-typed colours</td><td>Several near-identical greys in the CSS</td><td>Apply colour styles or variables everywhere</td></tr>
<tr><td>Fixed-width text boxes</td><td>Text that breaks awkwardly at other screen sizes</td><td>Use auto layout with fill or hug sizing</td></tr>
<tr><td>Lorem ipsum</td><td>Layouts that break once real copy arrives</td><td>Use real or realistic text from the start</td></tr>
<tr><td>Missing mobile menu</td><td>Guesswork on the most-used element on phones</td><td>Design the open and closed menu states</td></tr>
</tbody>
</table>
<p>None of these block a build, but each one adds questions and revision time. Fixing them in Figma takes minutes; fixing them after the theme is built takes longer.</p>
<h2 id="handover">7. Share it correctly</h2>
<p>Give the developer view access with permission to inspect and export, plus the link to the exact page or frame that's approved. Agree on how changes are requested during the build, for example as Figma comments, so nothing gets lost in email.</p>
<h2 id="checklist">Handoff checklist</h2>
<ol>
<li>Every template has desktop and mobile frames.</li>
<li>Repeated sections are components, with auto layout.</li>
<li>Colours, text styles and spacing use styles or variables.</li>
<li>Real content and edge cases are included.</li>
<li>Hover, focus, menu and form states are shown.</li>
<li>Icons export as SVG, photos are full size, fonts are licensed.</li>
<li>View and export access is shared, with the approved frames marked.</li>
</ol>
<p>Send a file like this and I can turn it into a responsive, editable <a href="/services/custom-wordpress-theme-development/">custom WordPress theme</a>. See how I work on <a href="/services/figma-to-wordpress/">Figma to WordPress</a> projects, or <a href="mailto:lekecermjani@gmail.com">send me your Figma link</a>.</p>
<h2 id="faq">FAQ</h2>
{faq_html(faq)}'''
posts.insert(0, dict(path=p,title="Figma to WordPress Handoff Checklist for Designers",
  desc="How to prepare a Figma file for WordPress development: file structure, styles and variables, components, real content, states, assets and sharing.",
  eyebrow="Blog", h1="Figma to WordPress handoff checklist.",
  lede="How to prepare a Figma file so it can be built into an accurate, editable WordPress theme.",
  body=art_section([("why","Why it matters"),("structure","Structure"),("styles","Styles"),("components","Components"),("content","Real content"),("states","States"),("assets","Assets &amp; fonts"),("problems","Common problems"),("handover","Sharing"),("checklist","Checklist"),("faq","FAQ")],inner),
  crumbs=[("/","Home"),("/blog/","Blog"),(p,"Figma to WordPress handoff checklist")],
  ld_nodes=article_ld(p,"Figma to WordPress Handoff Checklist for Designers","How to prepare a Figma file for WordPress theme development.",date=UPD)+[faq_ld(SITE+p,faq)],
  og_type="article", meta_line=NEW_META,
  image_alt="Seven-step Figma to WordPress handoff checklist: structure, styles, components, real content, states, assets and sharing"))

# ---------- sources, related guides and article metadata for every post ----------
# Sources are official documentation that backs specific claims in each post
# (every URL checked by hand; keep them current when the post changes).
REVIEWED, REVIEWED_LABEL = "2026-12-17", "December 17, 2026"
# Posts whose content changed after the last full review
UPDATED={"/blog/acf-flexible-content-guide/":("2026-12-23","December 23, 2026"),
 "/blog/custom-wordpress-theme-vs-page-builder/":("2026-12-23","December 23, 2026")}
S_VITALS=("https://web.dev/articles/vitals","Web Vitals (web.dev, Google)")
S_PSI=("https://pagespeed.web.dev/","PageSpeed Insights (Google)")
SOURCES={
 "/blog/custom-wordpress-theme-vs-page-builder/":[S_VITALS,S_PSI,
   ("https://developer.wordpress.org/themes/","Theme Handbook (WordPress.org)"),
   ("https://developer.wordpress.org/block-editor/","Block Editor Handbook (WordPress.org)"),
   ("https://www.advancedcustomfields.com/resources/blocks/","ACF Blocks (Advanced Custom Fields documentation)")],
 "/blog/acf-flexible-content-guide/":[
   ("https://www.advancedcustomfields.com/resources/flexible-content/","Flexible Content (Advanced Custom Fields documentation)"),
   ("https://www.advancedcustomfields.com/resources/have_rows/","have_rows() (Advanced Custom Fields documentation)"),
   ("https://www.advancedcustomfields.com/resources/register-fields-via-php/","Register fields via PHP (Advanced Custom Fields documentation)"),
   ("https://www.advancedcustomfields.com/resources/acf-fields-flexible_content-layout_title/","acf/fields/flexible_content/layout_title filter (Advanced Custom Fields documentation)"),
   ("https://www.advancedcustomfields.com/resources/local-json/","Local JSON (Advanced Custom Fields documentation)"),
   ("https://developer.wordpress.org/reference/functions/get_template_part/","get_template_part() (WordPress Code Reference)"),
   ("https://developer.wordpress.org/apis/security/escaping-data/","Escaping data (WordPress Common APIs Handbook)")],
 "/blog/how-to-hire-a-web-developer-in-kosovo/":[S_PSI,
   ("https://economy-finance.ec.europa.eu/euro/use-euro/euro-outside-euro-area_en","The euro outside the euro area (European Commission)"),
   ("https://www.timeanddate.com/time/zone/kosovo/pristina","Time zone in Pristina, Kosovo (timeanddate.com)"),
   ("https://wordpress.org/about/","About WordPress (WordPress.org)")],
 "/blog/why-hire-a-web-developer-in-kosovo/":[S_VITALS,
   ("https://economy-finance.ec.europa.eu/euro/use-euro/euro-outside-euro-area_en","The euro outside the euro area (European Commission)"),
   ("https://www.timeanddate.com/time/zone/kosovo/pristina","Time zone in Pristina, Kosovo (timeanddate.com)")],
 "/blog/wordpress-core-web-vitals-checklist/":[S_VITALS,
   ("https://web.dev/articles/lcp","Largest Contentful Paint (web.dev)"),
   ("https://web.dev/articles/inp","Interaction to Next Paint (web.dev)"),
   ("https://web.dev/articles/cls","Cumulative Layout Shift (web.dev)"),
   ("https://web.dev/blog/inp-cwv-launch","Interaction to Next Paint is officially a Core Web Vital (web.dev)"),
   ("https://support.google.com/webmasters/answer/9205520","Core Web Vitals report (Search Console Help)"),
   ("https://make.wordpress.org/core/2020/07/14/lazy-loading-images-in-5-5/","Lazy-loading images in WordPress 5.5 (Make WordPress Core)"),
   ("https://make.wordpress.org/core/2023/07/13/image-performance-enhancements-in-wordpress-6-3/","Image performance enhancements in WordPress 6.3 (Make WordPress Core)"),
   ("https://make.wordpress.org/core/2023/07/14/registering-scripts-with-async-and-defer-attributes-in-wordpress-6-3/","Registering scripts with async and defer in WordPress 6.3 (Make WordPress Core)")],
 "/blog/acf-blocks-vs-flexible-content/":[
   ("https://www.advancedcustomfields.com/resources/blocks/","ACF Blocks (Advanced Custom Fields documentation)"),
   ("https://www.advancedcustomfields.com/resources/acf-blocks-key-concepts/","ACF Blocks key concepts and block.json (Advanced Custom Fields documentation)"),
   ("https://www.advancedcustomfields.com/resources/flexible-content/","Flexible Content (Advanced Custom Fields documentation)"),
   ("https://developer.wordpress.org/reference/functions/register_block_type/","register_block_type() (WordPress Code Reference)"),
   ("https://developer.wordpress.org/block-editor/reference-guides/block-api/block-metadata/","Metadata in block.json (Block Editor Handbook)"),
   ("https://developer.wordpress.org/block-editor/reference-guides/block-api/block-templates/","Block templates and locking (Block Editor Handbook)")],
 "/blog/woocommerce-checkout-customization/":[
   ("https://woocommerce.com/document/woocommerce-store-editing/customizing-cart-and-checkout/","Customizing the cart and checkout pages (WooCommerce documentation)"),
   ("https://developer.woocommerce.com/docs/code-snippets/customising-checkout-fields","Customizing checkout fields using actions and filters (WooCommerce developer docs)"),
   ("https://developer.woocommerce.com/docs/block-development/extensible-blocks/cart-and-checkout-blocks/additional-checkout-fields/","Additional checkout fields API (WooCommerce developer docs)"),
   ("https://developer.woocommerce.com/docs/theming/theme-development/template-structure/","Template structure and overriding templates via a theme (WooCommerce developer docs)"),
   S_VITALS],
 "/blog/figma-to-wordpress-handoff-checklist/":[
   ("https://help.figma.com/hc/en-us/articles/360038662654-Guide-to-components-in-Figma","Guide to components in Figma (Figma Help Center)"),
   ("https://help.figma.com/hc/en-us/articles/15339657135383-Guide-to-variables-in-Figma","Guide to variables in Figma (Figma Help Center)"),
   ("https://help.figma.com/hc/en-us/articles/360040451373-Guide-to-auto-layout-in-Figma","Guide to auto layout in Figma (Figma Help Center)"),
   ("https://help.figma.com/hc/en-us/articles/15023124644247-Guide-to-Dev-Mode-in-Figma","Guide to Dev Mode in Figma (Figma Help Center)"),
   ("https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Cascading_variables/Using_custom_properties","Using CSS custom properties (MDN Web Docs)")],
}
RELATED={
 "/blog/custom-wordpress-theme-vs-page-builder/":["/blog/acf-blocks-vs-flexible-content/","/blog/wordpress-core-web-vitals-checklist/","/blog/figma-to-wordpress-handoff-checklist/"],
 "/blog/acf-flexible-content-guide/":["/blog/acf-blocks-vs-flexible-content/","/blog/figma-to-wordpress-handoff-checklist/","/blog/custom-wordpress-theme-vs-page-builder/"],
 "/blog/how-to-hire-a-web-developer-in-kosovo/":["/blog/why-hire-a-web-developer-in-kosovo/","/blog/figma-to-wordpress-handoff-checklist/","/blog/custom-wordpress-theme-vs-page-builder/"],
 "/blog/why-hire-a-web-developer-in-kosovo/":["/blog/how-to-hire-a-web-developer-in-kosovo/","/blog/woocommerce-checkout-customization/","/blog/wordpress-core-web-vitals-checklist/"],
 "/blog/wordpress-core-web-vitals-checklist/":["/blog/woocommerce-checkout-customization/","/blog/custom-wordpress-theme-vs-page-builder/","/blog/acf-blocks-vs-flexible-content/"],
 "/blog/acf-blocks-vs-flexible-content/":["/blog/acf-flexible-content-guide/","/blog/figma-to-wordpress-handoff-checklist/","/blog/wordpress-core-web-vitals-checklist/"],
 "/blog/woocommerce-checkout-customization/":["/blog/wordpress-core-web-vitals-checklist/","/blog/why-hire-a-web-developer-in-kosovo/","/blog/how-to-hire-a-web-developer-in-kosovo/"],
 "/blog/figma-to-wordpress-handoff-checklist/":["/blog/acf-flexible-content-guide/","/blog/acf-blocks-vs-flexible-content/","/blog/woocommerce-checkout-customization/"],
}
_TOPICS={"/blog/why-hire-a-web-developer-in-kosovo/":"Planning","/blog/how-to-hire-a-web-developer-in-kosovo/":"Planning","/blog/custom-wordpress-theme-vs-page-builder/":"Planning","/blog/figma-to-wordpress-handoff-checklist/":"Planning",
 "/blog/acf-flexible-content-guide/":"WordPress","/blog/acf-blocks-vs-flexible-content/":"WordPress","/blog/wordpress-core-web-vitals-checklist/":"WordPress","/blog/woocommerce-checkout-customization/":"WooCommerce"}
_BY={x["path"]:x for x in posts}
# schema.org "about": the main topics of each post
_ACF=("Advanced Custom Fields","https://www.advancedcustomfields.com/")
_WP=("WordPress","https://wordpress.org/")
ABOUT={"/blog/acf-flexible-content-guide/":[_ACF,_WP],"/blog/acf-blocks-vs-flexible-content/":[_ACF,_WP],
 "/blog/custom-wordpress-theme-vs-page-builder/":[_WP],"/blog/wordpress-core-web-vitals-checklist/":[("Core Web Vitals","https://web.dev/articles/vitals"),_WP],
 "/blog/woocommerce-checkout-customization/":[("WooCommerce","https://woocommerce.com/"),_WP],"/blog/figma-to-wordpress-handoff-checklist/":[("Figma","https://www.figma.com/"),_WP]}
# "mentions": the service pages a post links to, tied to the Service nodes on those pages
_SERVICES={pg["path"]:n for pg in services.pages for n in pg["ld_nodes"] if n.get("@type")=="Service"}
def service_mentions(body):
    return [{"@type":"Service","@id":n["@id"],"name":n["name"],"url":SITE+u} for u,n in _SERVICES.items() if f'href="{u}"' in body]
assert sorted(SOURCES)==sorted(_BY)==sorted(RELATED), "every post needs sources and related guides"

def sources_html(items):
    lis="".join(f'<li><a href="{u}" rel="noopener" target="_blank">{esc(n)}</a></li>' for u,n in items)
    return f'<h2 id="sources">Sources and further reading</h2>\n<ul class="sources">{lis}</ul>\n'

def related_guides(paths):
    cards="\n".join(f'<li><a href="{u}"><span class="kicker">{_TOPICS[u]}</span><h3>{_BY[u]["h1"]}</h3><p>{_BY[u]["desc"]}</p></a></li>' for u in paths)
    return f'''
  <section class="sec services">
    <div class="wrap">
      <div class="sec-head"><span class="tag">Keep reading</span><h2>Related guides.</h2></div>
      <ul class="cards">
{cards}
      </ul>
    </div>
  </section>'''

for x in posts:
    u=x["path"]
    upd,upd_label=UPDATED.get(u,(REVIEWED,REVIEWED_LABEL))
    # Sources go after the FAQ, before the author box; add them to "On this page" too.
    x["body"]=x["body"].replace('<div class="author">', sources_html(SOURCES[u])+'<div class="author">',1)
    x["body"]=x["body"].replace('</ol></nav>','<li><a href="#sources">Sources</a></li></ol></nav>',1)
    x["body"]+=related_guides(RELATED[u])
    text=re.sub(r"<[^>]+>"," ",x["body"].split('<article class="prose">',1)[1].split('<h2 id="sources">')[0])
    art=x["ld_nodes"][0]
    art.update({"dateModified":upd,"articleSection":_TOPICS[u],"wordCount":len(text.split()),
        "image":{"@type":"ImageObject","url":img_url(u),"width":1200,"height":630},
        "citation":[{"@type":"CreativeWork","name":n,"url":s} for s,n in SOURCES[u]]})
    if u in ABOUT: art["about"]=[{"@type":"Thing","name":n,"url":l} for n,l in ABOUT[u]]
    if service_mentions(x["body"]): art["mentions"]=service_mentions(x["body"])
    x["meta_line"]=re.sub(r' · Updated <time[^>]*>[^<]*</time>','',x["meta_line"])+f' · Updated <time datetime="{upd}">{upd_label}</time>'

# ---------- blog index ----------
p="/blog/"
LABELS={"/blog/why-hire-a-web-developer-in-kosovo/":D_LABEL,"/blog/wordpress-core-web-vitals-checklist/":UPD_LABEL,"/blog/acf-blocks-vs-flexible-content/":UPD_LABEL,"/blog/woocommerce-checkout-customization/":UPD_LABEL,"/blog/figma-to-wordpress-handoff-checklist/":UPD_LABEL}
GROUPS=[("Planning",["/blog/why-hire-a-web-developer-in-kosovo/","/blog/how-to-hire-a-web-developer-in-kosovo/","/blog/custom-wordpress-theme-vs-page-builder/","/blog/figma-to-wordpress-handoff-checklist/"]),
  ("WordPress",["/blog/acf-flexible-content-guide/","/blog/acf-blocks-vs-flexible-content/","/blog/wordpress-core-web-vitals-checklist/"]),
  ("WooCommerce",["/blog/woocommerce-checkout-customization/"])]
BY={x["path"]:x for x in posts}
assert sorted(BY)==sorted(u for _,us in GROUPS for u in us), "every post must appear in exactly one group"
TOPIC={u:g for g,us in GROUPS for u in us}
def card(x): return f'<li><a href="{x["path"]}"><span class="kicker">{TOPIC[x["path"]]} · {LABELS.get(x["path"],"November 26, 2026")}</span><h2>{x["h1"]}</h2><p>{x["desc"]}</p></a></li>'
cards="\n".join(card(x) for x in posts)
body=f'''
  <section class="sec light blog-index">
    <div class="wrap">
      <ul class="cards">
{cards}
      </ul>
      <p class="blog-cta">Need help with a project rather than an article? See my <a href="/services/">WordPress development services</a> or <a href="mailto:lekecermjani@gmail.com">send me a brief</a>.</p>
    </div>
  </section>'''
index=dict(path=p,title="WordPress Development Blog and Guides | Leke Cermjani",
  desc="Practical guides on custom WordPress themes, ACF, WooCommerce, Core Web Vitals and hiring a web developer in Kosovo, written by developer Leke Cermjani.",
  eyebrow="Blog", h1="Notes on WordPress development.",
  lede="Practical guides on custom themes, ACF, WooCommerce, site speed and hiring a web developer in Kosovo, written from real project work.",
  body=body, crumbs=[("/","Home"),(p,"Blog")], hero_fig=False, image_alt="Leke Cermjani's WordPress development blog: guides on custom themes, ACF, WooCommerce, speed and hiring in Kosovo", meta_line=f'Updated <time datetime="{UPD}">{UPD_LABEL}</time>',
  ld_nodes=[{"@type":"CollectionPage","@id":SITE+p+"#webpage","url":SITE+p,"name":"WordPress development blog","inLanguage":"en","isPartOf":{"@id":SITE+"/#website"},"mainEntity":{"@id":SITE+p+"#blog"},"primaryImageOfPage":img_url(p),"dateModified":UPD},{"@type":"Blog","@id":SITE+p+"#blog","url":SITE+p,"name":"Leke Cermjani's WordPress development blog","author":{"@id":PERSON},"inLanguage":"en",
    "blogPost":[{"@type":"BlogPosting","@id":SITE+x["path"]+"#article","headline":re.sub(r"<[^>]+>|&amp;","",x["title"]),"url":SITE+x["path"]} for x in posts]}])
index["meta_line"]=f'Updated <time datetime="{max([(REVIEWED,REVIEWED_LABEL)]+list(UPDATED.values()))[0]}">{max([(REVIEWED,REVIEWED_LABEL)]+list(UPDATED.values()))[1]}</time>'
index["ld_nodes"][0].update({"dateModified":max([REVIEWED]+[d for d,_ in UPDATED.values()]),"speakable":{"@type":"SpeakableSpecification","cssSelector":[".page-hero h1",".page-hero .lede"]}})
posts_all = posts+[index]
