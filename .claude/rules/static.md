---
paths:
  - "flask_template/static/**"
---

# Static files (CSS and assets)

- Layout: `static/css/style.css` (styles), `static/js/` (JavaScript, see the javascript rule), `static/img/` (images, create when needed).
- Design tokens: all colours, fonts, radii, spacing and transition times are CSS variables in `:root` at the top of `style.css`. They come from `DESIGN.md`. Use `var(--name)` everywhere else; never write a raw colour outside `:root`. Changing the look of the whole app must only need changes in `:root`.
- Your own CSS is plain CSS with no build step. Small CSS libraries (e.g. Swiper's CSS, animate.css) may be linked from a pinned jsDelivr URL in a template's `{% block head %}`; style them through the tokens. No utility frameworks (Tailwind, Bootstrap): they fight the design tokens.
- Fonts: Google Fonts or Fontshare `<link>` directly in `base.html`'s `<head>` (not inside a block, so every page gets it) is fine, or self-host in `static/fonts/`. Put the font names in `--font-body` / `--font-heading` with a system fallback, and list them in `DESIGN.md`.
- The design lab (`/design-lab`) keeps design options in `static/css/lab/<topic>-<a|b|c>.css`. These files may set their own `:root` tokens; when an option is chosen its tokens move into the real `:root` and its rules into `style.css` (see the `new-design` skill).
- Mobile first: write styles for a narrow screen, then widen with `@media (min-width: ...)`. Check it works at about 360 px wide.
- Animations: use `transition` and `@keyframes` on `transform` and `opacity` (smooth and cheap), keep them short (150-500 ms), and wrap non-essential motion so `@media (prefers-reduced-motion: reduce)` disables it.
- Keep text readable: enough contrast between text and background, base font size at least 16 px.
- Reuse existing classes and tokens before adding new ones. Name classes by what they are (`.card`, `.nav`), not how they look (`.red-big`).
- Images and other assets are referenced with `url_for('static', filename='...')`; give images a small file size.
