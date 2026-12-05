---
paths:
  - "flask_template/templates/**/*.html"
---

# Templates (views)

- Every page starts with `{% extends 'base.html' %}` and fills `{% block title %}` and `{% block content %}`. Shared layout (header, nav, footer) goes in `base.html` only.
- One subfolder per controller: `templates/<blueprint>/<page>.html`.
- Build links and form actions with `url_for('<blueprint>.<function>')` and static files with `url_for('static', filename='...')`. No hard-coded paths.
- No logic beyond display: loops, `if`, and printing values. Never query the database or compute things in a template; do that in the controller or model.
- Jinja auto-escapes output. Never use `|safe` on user input.
- Every `<form method="post">` and input has a clear `name`.
- No inline `style="..."`, `<script>` blocks or `onclick=` attributes. Styles go in `static/css/style.css`; scripts go in `static/js/` and are loaded in `{% block scripts %}` (see the javascript rule). Library `<script>`/`<link>` tags with pinned CDN URLs go in `{% block scripts %}` / `{% block head %}`.
- Design options live in `templates/design_lab/<topic>/a.html`, `b.html`, `c.html` (each extends `base.html`, uses sample content, no database). They are drafts: once the student picks one, it moves into the real template and the topic folder is deleted.
- Hook JavaScript to elements with `data-` attributes (`data-action="..."`), not with styling classes.
- Content and forms must work without JavaScript; JavaScript only enhances them.
- Use semantic, accessible markup: one `<h1>` per page, `alt` text on images, `<label>` for every input, buttons for actions and links for navigation.
