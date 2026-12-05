---
name: add-feature
description: Mini interview that turns a new idea ("I also want...") into small items appended to the build plan in PROJECT.md. Use when the student wants to add, change or brainstorm a feature after the project was defined, or when the build plan is finished.
---

# Add a feature

Quick brainstorm for one new feature. Use the language noted in `PROJECT.md`, plain words, no technical terms (see the rules in `new-project`). Do not write app code here.

## Steps

1. Read `PROJECT.md` (and `DESIGN.md`) so you know the app. If `PROJECT.md` is missing, run `new-project` instead.
2. If the student only has a vague wish, ask **one question at a time** (max 4):
   - What should a person be able to do that they cannot do now?
   - Who does it and when? What do they see afterwards?
   - Does it need to remember something new? (examples)
   - Is it needed for the first version, or can it wait?
   If they have no idea what to add, suggest 3-4 small, concrete improvements that fit the app and let them pick.
3. Summarise the feature in 2-3 plain lines and ask "Is this right?".
4. Break it into 1-4 small items, each buildable in one sitting and visible in the browser. Order them so each one works on its own.
5. Append them to **Build plan** in `PROJECT.md` as `- [ ] N. ...` (continue the numbering). Move things that are not needed now to **Later (not now)**. Do not rewrite or reorder the student's existing items without asking.
6. Tell them the next step: `/next` builds the first unchecked item. If the feature touches the look, the designer may want `/new-design`.
