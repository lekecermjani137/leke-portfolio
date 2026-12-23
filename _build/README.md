# Build scripts (not published: Jekyll skips folders starting with "_")

- `python3 _build/build.py` regenerates /services/, /wordpress-developer-kosovo/, /blog/, assets/site.css, sitemap.xml.
  Edit page content in `services.py` and `blog.py`, shared header/footer in `layout.py`.
- `sq.py` built /sq/index.html once from the English homepage. Edit /sq/index.html directly from now on.
- `home_update.py` was a one-off edit to index.html.

## Contact form and testimonials
- The project form (`BRIEF` in `layout.py`, also in `index.html` and `sq/index.html`) has no server. `web/components/Enhance.tsx` opens WhatsApp or the visitor's email app with the message filled in.
- The header logo is `images/logo-nav.webp` (216x168, 2x). `images/logo-full.webp` is only used by `og.py`.
- Testimonials: add a section only with real quotes and the person's permission.
