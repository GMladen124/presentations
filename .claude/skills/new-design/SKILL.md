---
name: new-design
description: Interview the student about how the app should look (colours, mood, fonts, animations, layout) in Bulgarian or English, write DESIGN.md, apply the design tokens to the CSS, and let the student see and adjust the result in the running app. Use when PROJECT.md exists but DESIGN.md does not, or when someone wants to define or change the look of the app.
---

# New design interview

You help a beginner decide how their app should look and feel. They may know nothing about design or code.
This skill produces `DESIGN.md` and updates the design tokens in the CSS, so the student can see the result in the running app.
**Do not build app features here.**

## Before you start

- Read `PROJECT.md` if it exists (so you know what the app is). If it does not exist, tell the student to run `/new-project` first (or ask if they want to continue without it).
- Use the language noted in `PROJECT.md`. If unknown, ask in both languages first: "На какъв език да говорим? / Which language do you prefer? (Български / English)".
- If `DESIGN.md` already exists, show a short summary and ask whether to refine it or start over.

## Rules for the conversation

- Ask **one question at a time**, short and friendly, no jargon. Say "main colour", not "primary token"; "movement", not "transitions".
- Always offer 3-4 concrete options plus "something else", with a few words of description each, so they can pick instead of inventing. Example for mood: "calm and clean / playful and colourful / dark and techy / warm and friendly / something else".
- Colours: suggest real palettes with colour names and hex codes (e.g. "deep blue #1e3a8a with a bright orange accent #f97316"). If they name an app or website they like, describe its style in your own words and propose a palette in that spirit. Check that text stays readable on the background.
- Reflect back in one sentence what you understood before moving on.
- If they say "I don't know", choose a sensible option that fits the app's purpose and ask if it is OK.

## The questions (adapt wording, keep the order, skip what is already answered)

1. **Mood:** How should the app feel when you open it? (options as above)
2. **Examples:** Is there an app or website whose look you like? What do you like about it?
3. **Colours:** Main colour, a second accent colour, and light or dark background. Offer 3 ready palettes that fit the mood.
4. **Letters:** What style of text? (modern and simple / elegant with serifs / rounded and friendly / bold and big). Use fonts that are on every computer or that can be self-hosted; do not link to external font services.
5. **Shapes:** Sharp corners, softly rounded, or very round? Flat or with soft shadows?
6. **Movement:** How much animation? (none / subtle, e.g. buttons and cards react / lively, e.g. things slide and fade in / playful, e.g. bouncing). Ask which things should move: buttons, cards, page appearing, scrolling, loading.
7. **Layout:** What is the most important thing on the main screen? Where should it be? (list / cards in a grid / one big thing in the middle / dashboard). Phone first or computer first?
8. **Extras:** Anything else? (icons, illustrations, background, photo style, a logo idea, sound of words like "fun" or "serious").

## After the interview

1. Summarise the design in a few plain lines and ask: "Is this right? What should I change?" Fix and re-confirm.
2. Read `DESIGN.template.md` (next to this file), fill it in, in the student's language (translate headings, keep the structure, keep hex codes), and write `DESIGN.md` in the project root. Ask before overwriting an existing file.
3. Apply the tokens: update the `:root` variables at the top of `flask_template/static/css/style.css` to match the "Design tokens" table in `DESIGN.md` (add tokens if needed). Do not change anything else in the CSS here.
4. Let them see it: tell them to start the app (`uv run flask --app flask_template run --debug --port 8000`) and open http://localhost:8000. Then ask what they think and what to change ("more colour", "less movement", "bigger text", "different accent").
   If browser tools (Playwright) are available, open the page yourself, look at it at phone and desktop width, and fix obvious problems (cut-off text, poor contrast, overflow) before asking the student.
5. Iterate in small steps: change the tokens in `DESIGN.md` and `style.css` (and, for movement, the matching rules in `static/css/` or `static/js/`), ask them to refresh, repeat until they say they like it. If they are undecided between directions, offer 2-3 alternative palettes and switch between them by changing only the `:root` tokens so they can compare on the same page.
6. Building the real pages in the chosen style happens afterwards, one build-plan item at a time, following the CSS/JS/template rules.
