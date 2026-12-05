---
name: sync
description: Get the teammates' latest work into the student's project and make the project run again (pull, resolve conflicts, refresh dependencies and database). Use when the student says "sync", "update", "get the latest" or "pull", or before starting work.
---

# Get the team's latest work

Use plain words with the student, in the language noted in `PROJECT.md`.

## Steps

1. Check this is a git project (`git rev-parse --is-inside-work-tree`); if not, tell them to ask their mentor how to `git clone` the project.
2. If the student has unsaved changes (`git status --short`), run the `save` skill first or ask whether to keep them aside. Never lose their work.
3. `git pull --rebase`. Then show in plain words what arrived: `git log --oneline` of the new commits and which areas changed (pages, database, design, tests).
4. Make the project run again, depending on what changed:
   - `pyproject.toml` or `uv.lock` changed: `uv sync`.
   - `flask_template/schema.sql` changed: tell them the database shape changed and run `init-db` and `seed-db` (this resets their local data; that is fine for local sample data).
   - `PROJECT.md` or `DESIGN.md` changed: read them again and mention what changed.
5. Run `uv run pytest` and report the result.

## Conflicts (two people changed the same lines)

1. Do not panic and do not choose a side blindly. Open each conflicted file (`git status` lists them) and read both versions.
2. Combine both people's intentions into one correct version, remove the conflict markers (`<<<<<<<`, `=======`, `>>>>>>>`), and explain in one or two plain sentences what you merged.
3. `git add` the file, `git rebase --continue`, run the tests.
4. If you cannot tell what both sides intended, ask the student which behaviour they want, or suggest asking the teammate.
5. Never use `--force`, `git reset --hard` or `git checkout --theirs/--ours` over a whole file without reading it. If the rebase gets confusing, `git rebase --abort` returns to where they were; explain that and ask the mentor.
