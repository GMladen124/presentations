---
name: save
description: Save the student's work and share it with the team (check tests, commit on the student's own branch, bring in the team's latest main, push, and open or update a pull request). Use when the student says "save", "commit", "push", "share my work" or "send it to the team".
---

# Save and share work

The student asked for this, so committing, pushing and opening a pull request is allowed. Use plain words with them, in the language noted in `PROJECT.md`.

How the team works (see "Working with GitHub" in `CLAUDE.md`): the team has its own fork of the template (`origin`). Each student works on their own branch `student/<name>`. `main` is protected: work reaches it only through a pull request that passes the tests and that a teammate approves (`/review`).

## Steps

1. Check this is a git project: `git rev-parse --is-inside-work-tree`. If not, explain that the project must be copied with `git clone` from the team's GitHub page (not a ZIP download) so work can be shared, and ask their mentor for help. Stop.
2. **Be on the student's own branch.** `git branch --show-current`:
   - starts with `student/`: good, continue.
   - `main` (or anything else): ask the student's first name in Latin letters (suggest one from `git config user.name`; turn Cyrillic into Latin, e.g. "Мария" -> `maria`). Run `git fetch origin`. If `origin/student/<name>` exists, `git switch student/<name>` (uncommitted changes come along; if git refuses, commit them on a new local branch first and merge). Otherwise `git switch -c student/<name>`. Tell them: "Your work now lives on your own branch, `student/<name>`. `main` is the team's finished version."
   Never commit on `main`: GitHub refuses pushes to it.
3. `git status --short`. If there is nothing to commit, check for commits not yet on GitHub (`git status -sb` shows "ahead") or a missing pull request; if there are none either, say so and stop (you may offer `/sync`).
4. Never save secrets or local data: `.env`, `instance/`, `*.sqlite`, `.venv/`, `.claude/settings.local.json`. If any appears in the status, do not add it, and check `.gitignore`.
5. Run `uv run pytest`. If tests fail, tell the student in plain words, offer to fix them, and do not commit broken work (GitHub would block the pull request anyway).
6. Stage only intended files by name or folder (not blindly `git add -A` if unknown files appear). Write a short English commit message in the imperative that says what changed ("Add recipe list page"). Commit.
7. **Bring in the team's latest work:** `git fetch origin`, then `git merge origin/main`. Use merge, not rebase: the branch is already on GitHub and rebasing would need a force push. If there are conflicts, follow the conflict steps in the `sync` skill. If teammates' changes came in, refresh what is needed (see the `sync` skill) and run `uv run pytest` again.
8. Push: `git push -u origin student/<name>`.
9. **Pull request** (asks the team to add this work to `main`). Find the team repo from `git remote get-url origin` (`<owner>/<repo>`). Always use the team repo, never the template it was forked from.
   - If `gh auth status` works: `gh pr list --repo <owner>/<repo> --head student/<name> --state open --json url,number`.
     - One is open: the new commits are already in it. Give the link.
     - None: `gh pr create --repo <owner>/<repo> --base main --head student/<name> --title "<short summary>" --body "<what changed, in plain words, and how to try it>"`. Give the link.
   - Without `gh`: give the link `https://github.com/<owner>/<repo>/compare/main...student/<name>?expand=1` and tell them to click **Create pull request** (or update the existing one, which happens by itself).
10. Tell the student, in plain words: what was saved (number of files, one line), whether teammates' changes arrived, the pull request link, that GitHub now runs the tests (a green check after a few minutes), and that a teammate approves it with `/review`. After it is merged, everyone runs `/sync`.

## Rules

- Never `git push --force`, `git reset --hard`, `git rebase` of pushed work, or delete branches. Never discard someone else's changes.
- Never push to `main`, never merge your own pull request, never skip hooks (`--no-verify`), never try to get around the branch protection.
- Keep pull requests small: one feature or fix each. One branch per student is reused for every pull request; after a merge the next `/save` simply continues on it.
- If anything unexpected happens (rejected push, detached state, unfamiliar error), stop, explain simply, and suggest asking the mentor instead of improvising.
