---
paths:
  - "flask_template/models/**/*.py"
  - "flask_template/db.py"
  - "flask_template/schema.sql"
  - "flask_template/seed.py"
---

# Models and database

- One module per table in `models/`, e.g. `models/messages.py`. This is the only place SQL is written.
- Get the connection with `get_db()` from `..db`. Never open `sqlite3.connect` yourself.
- Always use `?` placeholders for values. Never build SQL with f-strings or `+`.
- Functions that write must call `db.commit()`. Reads return `fetchall()` / `fetchone()` rows (they support `row["column"]`).
- Plain functions with a docstring, e.g. `get_all()`, `get_by_id(id)`, `create(...)`, `update(...)`, `delete(...)`. No classes needed.
- `schema.sql`: every table starts with `DROP TABLE IF EXISTS <t>;` then `CREATE TABLE <t> (...)`. `id INTEGER PRIMARY KEY AUTOINCREMENT` on every table. Changing it means re-running `init-db` (this wipes data; tell the user).
- Every model function needs a test in `tests/models/`.
- Sample data: for every table, add a few realistic rows to `flask_template/seed.py` (using the model functions, in the language of the app) so every page looks real. `schema.sql` contains no data. Run with `uv run flask --app flask_template seed-db` after `init-db`.
