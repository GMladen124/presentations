---
paths:
  - "flask_template/static/js/**/*.js"
---

# JavaScript

- Plain modern JavaScript (ES2020+) only. No frameworks, no npm, no bundlers, no CDN scripts.
- `js/main.js` is loaded on every page; page-specific code goes in `js/<feature>.js` and is loaded from that page's template via `{% block scripts %}` with `defer`.
- JavaScript only enhances: the page must still show its content and forms must still submit without it. Add behaviour to existing elements instead of building the page in JS.
- Find elements with `data-` attributes (`<button data-action="like">` -> `document.querySelector('[data-action="like"]')`), never by styling classes, so designers can restyle freely.
- Animations: prefer CSS (`transition`, `@keyframes`, toggling a class from JS). Use JS only for things CSS cannot do (scroll triggers, sequencing, counters). Respect `prefers-reduced-motion: reduce` by turning animations off.
- Talk to the server with `fetch()` against a normal controller route that returns `jsonify(...)`. Never build SQL or trust data in the browser; the controller validates everything again.
- Insert text with `textContent`, never `innerHTML` with user data.
- `const`/`let`, never `var`. Small functions with clear names; wrap page code in `document.addEventListener("DOMContentLoaded", ...)` or use `defer` and run directly.
- No `console.log` left behind and no inline `onclick="..."` attributes in templates.
- Colours, sizes and timings come from the CSS variables in `style.css` (`getComputedStyle(document.documentElement).getPropertyValue("--color-primary")`), not hard-coded in JS.
