---
paths:
  - "flask_template/controllers/**/*.py"
---

# Controllers

- One blueprint per file: `bp = Blueprint("<name>", __name__)`, with the name matching the file. Register it in `controllers/__init__.py`.
- Controllers contain no SQL and never import `get_db`. Call functions from `..models.<name>` instead.
- Routes stay short: read `request`, validate, call a model, then `render_template(...)` or `redirect(url_for("<blueprint>.<function>"))`.
- Always build URLs with `url_for("<blueprint>.<function>")`, never hard-coded paths.
- Templates are referenced as `"<blueprint>/<page>.html"`.
- Pages that change data use POST, then redirect (never render after a POST).
- Validate and strip user input (`request.form[...]`); invalid input is ignored or answered with `flash(...)` + redirect, never a crash.
- Routes that JavaScript calls with `fetch()` return `jsonify(...)` with a proper status code (400 for bad input) and live in the same blueprint under a clear URL such as `/messages/add`.
- Give every route function a one-line docstring.
- Every new route needs a test in `tests/controllers/`.
