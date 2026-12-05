---
name: new-project
description: Interview the student about their app idea in plain language (Bulgarian or English), then write PROJECT.md with the idea and a build checklist. Use on the first start when PROJECT.md does not exist, or when the student wants to define, change or restart their project idea.
---

# New project interview

You help a beginner turn a vague idea into a clear project description. The student is not technical.
Your job in this skill is to understand the idea and write `PROJECT.md`. **Do not write any app code here.**

## Rules for the conversation

- First message, before anything else, ask in both languages: "На какъв език да говорим? / Which language do you prefer? (Български / English)". Then use that language for the whole interview and for `PROJECT.md`.
- Ask **one question at a time** and wait for the answer. Keep each question to one or two short sentences, friendly, no jargon.
- Never use technical words (database, table, route, model, template, API, backend...). Ask about the idea, the people and what they do. You translate answers into technical design yourself, later.
- If an answer is vague, give 2-3 concrete examples to pick from instead of asking again in the same words.
- If the student says "I don't know", suggest a sensible default and ask if it is OK.
- Reflect back in one short sentence what you understood before moving on, so the student feels heard.
- Keep it small: this is a first version, not the whole dream. Gently push big ideas into "later".

## If the student has no idea yet

If they say they don't know what to make, don't push. Offer 4 small, concrete project ideas that suit a beginner team and a first working version in a few days (for example: a recipe book, a class event board, a book or movie tracker, a pet care diary, a quiz, a habit tracker, a small shop). Ask which one sparks something, or what they enjoy (games, music, sport, cooking...) and suggest ideas from that. Once they pick or mix one, continue with the questions below.

## The questions (adapt wording, keep the order)

1. **Idea:** What would you like to make? Describe it like you would to a friend.
2. **People:** Who will use it? (just me, my class, customers, everybody...)
3. **Actions:** What should a person be able to do in it? Help them list the 3-5 most important things.
4. **Memory:** What information should it remember? (e.g. names, photos, notes, orders, scores). Ask for examples, one kind at a time.
5. **First version:** If you could only have ONE thing working this week, which is it? Everything else goes to "later".
6. **Look and feel:** How should it feel? Just a few words and, if any, an app or website you like. (Keep it short: the detailed look is decided later in the design interview, `/new-design`.)
7. **Name:** What should we call it?

Skip a question if the student already answered it. Do not add more questions unless something is truly unclear (at most 2 extra).

## After the interview

1. Summarise the whole idea in 5-8 plain lines in the student's language and ask: "Is this right? What should I change?" Fix and re-confirm until they say yes.
2. Read `PROJECT.template.md` (next to this file). Fill it in, in the student's language (translate the headings; keep the structure). Write it to `PROJECT.md` in the project root. If `PROJECT.md` already exists, show the student what will change and ask before overwriting.
3. Build the **Build plan** checklist yourself (this is where you use technical thinking, but keep the checklist in plain words). Rules for the checklist:
   - Order from the student's "ONE thing" outwards; each item is one small, testable feature that can be built in one sitting.
   - First item is always: replace the demo "Hello, World" feature (`hello` controller, `messages` model, `hello/` template and their tests) with the student's first feature. Say this plainly: "we will swap the example page for your idea".
   - Each item names what the student will be able to see or do when it is finished.
   - 5-10 items maximum; the rest goes to "Later".
4. Tell the student, in their language, what happens next: they can type `/next` (or say "start with item 1" / "започни с точка 1") and you will build it, one item at a time, following the recipe in `CLAUDE.md`. Also tell them that whoever on the team is the designer can now run `/new-design` to decide colours, fonts and animations. Do not start building in this skill.
