---
paths:
  - "flask_template/static/**"
---

# Static files (CSS and assets)

- Layout: `static/css/style.css` (styles), `static/js/` (JavaScript, see the javascript rule), `static/img/` (images, create when needed).
- Design tokens: all colours, fonts, radii, spacing and transition times are CSS variables in `:root` at the top of `style.css`. They come from `DESIGN.md`. Use `var(--name)` everywhere else; never write a raw colour outside `:root`. Changing the look of the whole app must only need changes in `:root`.
- Plain CSS only: no frameworks and no build steps. Self-host fonts in `static/fonts/` instead of linking to a CDN.
- Mobile first: write styles for a narrow screen, then widen with `@media (min-width: ...)`. Check it works at about 360 px wide.
- Animations: use `transition` and `@keyframes` on `transform` and `opacity` (smooth and cheap), keep them short (150-500 ms), and wrap non-essential motion so `@media (prefers-reduced-motion: reduce)` disables it.
- Keep text readable: enough contrast between text and background, base font size at least 16 px.
- Reuse existing classes and tokens before adding new ones. Name classes by what they are (`.card`, `.nav`), not how they look (`.red-big`).
- Images and other assets are referenced with `url_for('static', filename='...')`; give images a small file size.
