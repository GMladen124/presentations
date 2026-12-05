---
name: save
description: Save the student's work and share it with the team (check tests, commit with a clear message, get teammates' changes, push). Use when the student says "save", "commit", "push" or "share my work".
---

# Save and share work

The student asked for this, so committing and pushing is allowed. Use plain words with them, in the language noted in `PROJECT.md`. The team works on the shared `main` branch with small, frequent saves.

## Steps

1. Check this is a git project: `git rev-parse --is-inside-work-tree`. If not, explain that the project must be copied with `git clone` from the team's GitHub page (not a ZIP download) so work can be shared, and ask their mentor for help. Stop.
2. `git status --short`. If there is nothing to save, say so and stop (you may still offer `/sync`).
3. Never save secrets or local data: `.env`, `instance/`, `*.sqlite`, `.venv/`. If any appears in the status, do not add it, and check `.gitignore`.
4. Run `uv run pytest`. If tests fail, tell the student in plain words, offer to fix them, and do not commit broken work (unless they insist, then say clearly it is not working yet in the message).
5. Stage only intended files by name or folder (not blindly `git add -A` if unknown files appear). Write a short English commit message in the imperative that says what changed ("Add recipe list page"), without technical jargon where possible. Commit.
6. Get teammates' work first: `git pull --rebase`. If there are conflicts, follow the conflict steps in the `sync` skill.
7. Run `uv run pytest` again if teammates' changes came in. Then `git push`.
8. Tell the student, in plain words, what was saved and shared (number of files, a one-line summary) and whether teammates' changes arrived.

## Rules

- Never `git push --force`, `git reset --hard`, or delete branches. Never discard someone else's changes.
- Never skip hooks (`--no-verify`).
- If anything unexpected happens (rejected push, detached state, unfamiliar error), stop, explain simply, and suggest asking the mentor instead of improvising.
