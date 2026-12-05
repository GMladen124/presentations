---
paths:
  - "tests/**/*.py"
---

# Tests

- Use pytest. `tests/` mirrors the package: `tests/controllers/test_<name>.py`, `tests/models/test_<name>.py`. JSON routes used by JavaScript are tested like any route (check `response.get_json()`). Test file names must be unique across folders.
- `test_smoke.py` opens every plain GET page; if a new page needs data to load, give it a seed row or its own test.
- Use the fixtures from `tests/conftest.py`: `app` (fresh temporary database) and `client` (HTTP test client). Never touch the real `instance/` database.
- Model tests run inside `with app.app_context():`.
- Controller tests use `client.get(...)` / `client.post(...)` and check the response (`response.data`, `response.status_code`, `response.headers["Location"]` for redirects).
- Cover the happy path and at least one bad input (empty or missing form field) for every route and model function.
- One behaviour per test, named `test_<what_it_does>`. No `print`, no sleeping.
- Run `uv run pytest` after every change; do not report a task as done while tests fail. Fix the code, not the test, unless the test is wrong.
