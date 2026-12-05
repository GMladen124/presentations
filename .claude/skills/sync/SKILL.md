---
name: sync
description: Get the team's latest work (main) into the student's own branch and make the project run again (merge, resolve conflicts, refresh dependencies and database). Can also bring in improvements from the original template. Use when the student says "sync", "update", "get the latest" or "pull", before starting work, or when the mentor announces template updates.
---

# Get the team's latest work

Use plain words with the student, in the language noted in `PROJECT.md`.
`main` on the team's fork (`origin`) is the team's finished version; the student works on `student/<name>` (see "Working with GitHub" in `CLAUDE.md`).

## Steps

1. Check this is a git project (`git rev-parse --is-inside-work-tree`); if not, tell them to ask their mentor how to `git clone` the team's fork.
2. If the student has unsaved changes (`git status --short`), run the `save` skill first or ask whether to keep them aside. Never lose their work.
3. Make sure they are on their own branch, as in step 2 of the `save` skill (create or switch to `student/<name>`).
4. `git fetch origin`. If `origin/student/<name>` has commits this computer does not have (they worked elsewhere), `git merge origin/student/<name>` first.
5. `git merge origin/main`. Then show in plain words what arrived: the new commits (`git log --oneline HEAD@{1}..HEAD`) and which areas changed (pages, database, design, tests).
6. Make the project run again, depending on what changed:
   - `pyproject.toml` or `uv.lock` changed: `uv sync`.
   - `flask_template/schema.sql` changed: tell them the database shape changed and run `init-db` and `seed-db` (this resets their local data; that is fine for local sample data).
   - `PROJECT.md` or `DESIGN.md` changed: read them again and mention what changed.
7. Run `uv run pytest` and report the result. The merge is shared with the team the next time they `/save`.

## Improvements from the template (only when asked)

When the student or mentor asks for the template's updates ("get the template updates"):

1. The template's address is in `CLAUDE.md` ("Working with GitHub"). If `git remote get-url upstream` fails, `git remote add upstream <template address>`.
2. Save or set aside local changes first, be on `student/<name>`, then `git fetch upstream` and `git merge upstream/main`.
3. Conflicts: template updates are mostly in `.claude/`, `README*`, `CLAUDE.md`, `.github/` and shared tooling. Keep the team's own app (their pages, models, `PROJECT.md`, `DESIGN.md`, tokens) and take the template's improvements to the tooling; combine where both changed.
4. Run the tests, then the `save` skill, so the update reaches `main` through a pull request like any other change.

## Conflicts (two people changed the same lines)

1. Do not panic and do not choose a side blindly. Open each conflicted file (`git status` lists them) and read both versions.
2. Combine both people's intentions into one correct version, remove the conflict markers (`<<<<<<<`, `=======`, `>>>>>>>`), and explain in one or two plain sentences what you merged.
3. `git add` the files, finish with `git commit --no-edit`, run the tests.
4. If you cannot tell what both sides intended, ask the student which behaviour they want, or suggest asking the teammate.
5. Never use `--force`, `git reset --hard` or `git checkout --theirs/--ours` over a whole file without reading it. If the merge gets confusing, `git merge --abort` returns to where they were; explain that and ask the mentor.
