<?xml version="1.0" encoding="UTF-8"?>
<!-- Human-friendly view of /sitemap.xml. Browsers apply this stylesheet;
     search engines read the XML and ignore it. -->
<xsl:stylesheet version="1.0"
  xmlns:xsl="http://www.w3.org/1999/XSL/Transform"
  xmlns:s="http://www.sitemaps.org/schemas/sitemap/0.9"
  xmlns:xhtml="http://www.w3.org/1999/xhtml"
  xmlns:image="http://www.google.com/schemas/sitemap-image/1.1"
  exclude-result-prefixes="s xhtml image">
  <xsl:output method="html" encoding="UTF-8" indent="yes"/>

  <xsl:variable name="site" select="'https://leke.dev'"/>

  <xsl:template match="/">
    <html lang="en">
      <head>
        <meta charset="UTF-8"/>
        <meta name="viewport" content="width=device-width, initial-scale=1"/>
        <meta name="robots" content="noindex, follow"/>
        <title>Sitemap | Leke Cermjani</title>
        <link rel="icon" href="/favicon.svg" type="image/svg+xml"/>
        <link rel="stylesheet" href="/assets/fonts/fonts.css"/>
        <style>
          :root{--noir:#001306;--charcoal:#001B08;--ivory:#EDFAF2;--muted:rgba(237,250,242,.68);--line:rgba(237,192,106,.2);--gold:#EDC06A;--champagne:#F9D58A}
          *{box-sizing:border-box}
          html{background:var(--noir)}
          body{margin:0;color:var(--ivory);font-family:Roboto,system-ui,-apple-system,"Segoe UI",Arial,sans-serif;font-weight:300;font-size:16px;line-height:1.6;-webkit-font-smoothing:antialiased}
          a{color:inherit}
          .wrap{max-width:1080px;margin:0 auto;padding:0 24px}
          header{padding:56px 0 36px;border-bottom:1px solid var(--line)}
          .brand{display:inline-flex;align-items:center;gap:12px;text-decoration:none;color:var(--gold);font-size:14px;letter-spacing:.08em;text-transform:uppercase;margin-bottom:28px}
          h1{font-family:"Playfair Display",Georgia,serif;font-weight:400;font-size:clamp(38px,6vw,64px);line-height:1.05;margin:0 0 14px;letter-spacing:-.01em}
          h1 em{color:var(--gold)}
          .lede{color:var(--muted);max-width:640px;margin:0}
          .stats{display:flex;flex-wrap:wrap;gap:10px;margin-top:26px}
          .chip{border:1px solid var(--line);border-radius:999px;padding:6px 14px;font-size:13px;color:var(--champagne)}
          .chip b{color:var(--gold);font-weight:500}
          section{padding:40px 0 8px}
          h2{font-family:"Playfair Display",Georgia,serif;font-weight:400;font-size:26px;margin:0 0 16px;display:flex;align-items:baseline;gap:12px}
          h2 small{font-family:Roboto,system-ui,sans-serif;font-size:13px;color:var(--muted)}
          table{width:100%;border-collapse:collapse;font-size:15px}
          th{text-align:left;font-weight:400;font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--gold);padding:10px 12px;border-bottom:1px solid var(--line)}
          td{padding:14px 12px;border-bottom:1px solid var(--line);vertical-align:top}
          tr:hover td{background:rgba(201,168,76,.05)}
          .page a{text-decoration:none;font-weight:400;color:var(--ivory)}
          .page a:hover{color:var(--gold)}
          .path{display:block;font-size:13px;color:var(--muted);word-break:break-all}
          .langs a,.img a{display:inline-block;font-size:12px;text-decoration:none;border:1px solid var(--line);border-radius:999px;padding:2px 10px;margin:0 6px 6px 0;color:var(--champagne)}
          .langs a:hover,.img a:hover{border-color:var(--gold);color:var(--gold)}
          .date{white-space:nowrap;color:var(--muted);font-variant-numeric:tabular-nums}
          footer{padding:40px 0 56px;color:var(--muted);font-size:13px}
          footer a{color:var(--gold)}
          @media (max-width:720px){
            thead{display:none}
            table,tbody,tr,td{display:block;width:100%}
            tr{border-bottom:1px solid var(--line);padding:12px 0}
            td{border:0;padding:4px 0}
            .date::before{content:"Updated ";}
          }
        </style>
      </head>
      <body>
        <header>
          <div class="wrap">
            <a class="brand" href="/" aria-label="leke.dev"><img src="/images/logo-full.webp" alt="" width="124" height="96"/></a>
            <h1>Site<em>map</em></h1>
            <p class="lede">Every page on leke.dev, with its language versions and last update. This is the XML sitemap search engines read, shown here in a readable form.</p>
            <div class="stats">
              <span class="chip"><b><xsl:value-of select="count(s:urlset/s:url)"/></b> pages</span>
              <span class="chip"><b><xsl:value-of select="count(s:urlset/s:url[contains(s:loc,'/blog/')])"/></b> blog</span>
              <span class="chip"><b><xsl:value-of select="count(s:urlset/s:url[contains(s:loc,'/services/')])"/></b> services</span>
              <span class="chip"><b><xsl:value-of select="count(s:urlset/s:url/image:image)"/></b> images</span>
            </div>
          </div>
        </header>
        <main class="wrap">
          <xsl:call-template name="group">
            <xsl:with-param name="title" select="'Pages'"/>
            <xsl:with-param name="urls" select="s:urlset/s:url[not(contains(s:loc,'/blog/')) and not(contains(s:loc,'/services/'))]"/>
          </xsl:call-template>
          <xsl:call-template name="group">
            <xsl:with-param name="title" select="'Services'"/>
            <xsl:with-param name="urls" select="s:urlset/s:url[contains(s:loc,'/services/')]"/>
          </xsl:call-template>
          <xsl:call-template name="group">
            <xsl:with-param name="title" select="'Blog'"/>
            <xsl:with-param name="urls" select="s:urlset/s:url[contains(s:loc,'/blog/')]"/>
          </xsl:call-template>
        </main>
        <footer>
          <div class="wrap">Search engines read the same file as XML; the styling is only for people. · <a href="/">Back to leke.dev</a></div>
        </footer>
      </body>
    </html>
  </xsl:template>

  <xsl:template name="group">
    <xsl:param name="title"/>
    <xsl:param name="urls"/>
    <xsl:if test="$urls">
      <section>
        <h2><xsl:value-of select="$title"/> <small><xsl:value-of select="count($urls)"/></small></h2>
        <table>
          <thead><tr><th>Page</th><th>Languages</th><th>Image</th><th>Updated</th></tr></thead>
          <tbody>
            <xsl:for-each select="$urls">
              <xsl:sort select="s:loc"/>
              <xsl:variable name="path" select="substring-after(s:loc, $site)"/>
              <tr>
                <td class="page">
                  <a href="{$path}"><xsl:call-template name="label"><xsl:with-param name="path" select="$path"/></xsl:call-template></a>
                  <span class="path"><xsl:value-of select="s:loc"/></span>
                </td>
                <td class="langs">
                  <xsl:for-each select="xhtml:link[@rel='alternate']">
                    <a href="{substring-after(@href, $site)}" hreflang="{@hreflang}"><xsl:value-of select="@hreflang"/></a>
                  </xsl:for-each>
                </td>
                <td class="img">
                  <xsl:for-each select="image:image">
                    <a href="{substring-after(image:loc, $site)}">view</a>
                  </xsl:for-each>
                </td>
                <td class="date"><time datetime="{s:lastmod}"><xsl:call-template name="us-date"><xsl:with-param name="d" select="s:lastmod"/></xsl:call-template></time></td>
              </tr>
            </xsl:for-each>
          </tbody>
        </table>
      </section>
    </xsl:if>
  </xsl:template>

  <!-- Page names: filled in from each page's title by web/scripts/import_site.py -->
  <xsl:template name="label">
    <xsl:param name="path"/>
    <xsl:choose>
      <xsl:when test="$path = '/'">Web Developer in Prishtina, Kosovo</xsl:when>
      <xsl:when test="$path = '/blog/'">WordPress Development Blog and Guides</xsl:when>
      <xsl:when test="$path = '/blog/acf-blocks-vs-flexible-content/'">ACF Blocks vs Flexible Content: Which Should You Use?</xsl:when>
      <xsl:when test="$path = '/blog/acf-flexible-content-guide/'">ACF Flexible Content Tutorial: Copy-Paste PHP Examples</xsl:when>
      <xsl:when test="$path = '/blog/custom-wordpress-theme-vs-page-builder/'">Custom WordPress Theme vs Page Builder: Which to Choose?</xsl:when>
      <xsl:when test="$path = '/blog/figma-to-wordpress-handoff-checklist/'">Figma to WordPress Handoff Checklist for Designers</xsl:when>
      <xsl:when test="$path = '/blog/how-to-hire-a-web-developer-in-kosovo/'">How to Hire a Web Developer in Kosovo: A Checklist</xsl:when>
      <xsl:when test="$path = '/blog/why-hire-a-web-developer-in-kosovo/'">Why Hire a Web Developer in Kosovo? 8 Business Benefits</xsl:when>
      <xsl:when test="$path = '/blog/woocommerce-checkout-customization/'">WooCommerce Checkout Customization: A Practical Guide</xsl:when>
      <xsl:when test="$path = '/blog/wordpress-core-web-vitals-checklist/'">WordPress Core Web Vitals Checklist: Fix LCP, INP, CLS</xsl:when>
      <xsl:when test="$path = '/services/'">WordPress Development Services</xsl:when>
      <xsl:when test="$path = '/services/custom-wordpress-theme-development/'">Custom WordPress Theme Developer for Hire</xsl:when>
      <xsl:when test="$path = '/services/figma-to-wordpress/'">Figma to WordPress Development Service</xsl:when>
      <xsl:when test="$path = '/services/woocommerce-development/'">WooCommerce Development Services</xsl:when>
      <xsl:when test="$path = '/sq/'">Web Developer në Kosovë</xsl:when>
      <xsl:when test="$path = '/sq/dyqan-online/'">Krijimi i dyqanit online në Kosovë</xsl:when>
      <xsl:when test="$path = '/sq/krijimi-i-faqeve-te-internetit/'">Krijimi i faqeve të internetit në Kosovë</xsl:when>
      <xsl:when test="$path = '/sq/sa-kushton-nje-faqe-interneti-ne-kosove/'">Sa kushton një faqe interneti në Kosovë?</xsl:when>
      <xsl:when test="$path = '/sq/zhvillues-wordpress-kosove/'">Zhvillues WordPress në Kosovë</xsl:when>
      <xsl:when test="$path = '/wordpress-developer-kosovo/'">WordPress Developer in Kosovo</xsl:when>
      <xsl:otherwise><xsl:value-of select="$path"/></xsl:otherwise>
    </xsl:choose>
  </xsl:template>
  <!-- 2026-12-12 -> Dec 12, 2026 -->
  <xsl:template name="us-date">
    <xsl:param name="d"/>
    <xsl:variable name="m" select="number(substring($d, 6, 2))"/>
    <xsl:value-of select="concat(substring('JanFebMarAprMayJunJulAugSepOctNovDec', ($m - 1) * 3 + 1, 3), ' ', number(substring($d, 9, 2)), ', ', substring($d, 1, 4))"/>
  </xsl:template>
</xsl:stylesheet>
