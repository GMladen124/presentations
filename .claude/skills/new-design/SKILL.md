---
name: new-design
description: Design how the app (or one page or section of it) looks. Short interview in Bulgarian or English, finds inspiration from award-winning sites with the Awwwards MCP, builds 3 different design options the student compares side by side in the browser (/design-lab), then applies the chosen or mixed option, writes DESIGN.md and sets the CSS tokens. Use when PROJECT.md exists but DESIGN.md does not, when someone wants to define or change the look of the app, or wants design options for a specific page or section ("make the home page prettier", "3 ideas for the header").
---

# New design

You help a beginner decide how their app, or one part of it, should look and feel. They may know nothing about design or code.
Instead of describing designs in words, you **build 3 different options** they can see in the browser, side by side, and pick from or mix.
This skill produces design options in the design lab, then `DESIGN.md`, the CSS tokens and the chosen design.
**Do not build app features (database, routes with data) here.**

## Before you start

- Read `PROJECT.md` (so you know what the app is). If it does not exist, tell the student to run `/new-project` first (or ask if they want to continue without it).
- Use the language noted in `PROJECT.md`. If unknown, ask in both languages first: "На какъв език да говорим? / Which language do you prefer? (Български / English)".
- Decide the **scope** from the request, and say it back in one sentence:
  - **Whole look** (first run, no `DESIGN.md`, or "change the whole look"): the options are 3 versions of the main screen, each with its own colours, fonts, shapes and movement. The topic name is `home`.
  - **One page or section** ("the home page", "the header", "the cards", "the login page"): the options are 3 versions of just that part, inside the existing look from `DESIGN.md` unless the student wants to change it. The topic name is short kebab-case, e.g. `header`, `recipe-card`, `login-page`.
  If it is unclear, ask: "Should I design the whole look of the app, or one page or part of it?"
- If `DESIGN.md` exists, show a 3-line summary of it first.

## Rules for the conversation

- Ask **one question at a time**, short and friendly, no jargon. Say "main colour", not "primary token"; "movement", not "transitions".
- Offer 3-4 concrete options plus "something else", with a few words each, so they can pick instead of inventing.
- Reflect back in one sentence what you understood before moving on.
- If they say "I don't know", choose something that fits the app and move on: the 3 options will show them choices anyway.
- Keep the interview short: the options in the browser do the real work.

## 1. Short interview (skip what is already answered or in DESIGN.md)

For the **whole look**:
1. **Mood:** How should the app feel? (calm and clean / playful and colourful / dark and techy / warm and friendly / bold and editorial / something else)
2. **Examples:** Is there an app or website whose look you like? What do you like about it?
3. **Colours:** Any colours you love or hate? Light or dark background?
4. **Movement:** How much animation? (none / subtle: buttons and cards react / lively: things slide and fade in while scrolling / wow: big scroll effects, 3D, playful)
5. **Main screen:** What is the most important thing on the main screen? (list / cards in a grid / one big thing in the middle / dashboard)

For **one page or section**: what it must show, what they dislike about the current version (if any), and how bold the change may be (small polish / clearly different / surprise me).

## 2. Find inspiration (Awwwards MCP)

If the `awwwards` MCP tools are available:
- Use `search_sites` with the mood, colours and type of site (and `list_categories` for valid filters) to find award-winning sites that fit. Use `get_site_details` or `compare_sites` on the best 3-6 to learn their design DNA (colours, fonts, layout, motion), and `search_elements` / `get_site_elements` for a page part (headers, cards, menus, footers). `create_design_brief` can turn 2-5 chosen sites into a build brief.
- Choose **3 references that differ from each other**, one per option (e.g. a minimal one, a bold editorial one, a playful animated one).
- Show the student the 3 sites: name, link, and one plain sentence on what you will borrow ("big bold headline and lots of white space").
- Inspiration only: take ideas (layout, colour mood, type style, kind of motion). Never copy a site's code, text, images, logos or brand. Content and screenshots belong to Awwwards and the site creators.

If the tools are not available (no Node.js, or the server is off), say so in one line and continue with your own design knowledge. Never block on it.

## 3. Build 3 options in the design lab

Each option is a full page the student can open. For topic `<topic>` and option `<x>` in `a`, `b`, `c`:

- `flask_template/templates/design_lab/<topic>/<x>.html`: extends `base.html`, fills `title`, `content`, and loads its own CSS in `{% block head %}`:
  `<link rel="stylesheet" href="{{ url_for('static', filename='css/lab/<topic>-<x>.css') }}">`
  plus any library tags (pinned CDN URLs) and its script in `{% block scripts %}`.
- `flask_template/static/css/lab/<topic>-<x>.css`: starts with its own `:root` tokens (same token names as `style.css`), then the rules for this option. It loads after `style.css`, so it overrides it.
- `flask_template/static/js/lab/<topic>-<x>.js` only if the option has interaction or animation.

The three options must be **clearly different**, not three shades of one idea: change layout, typography, colour mood and motion. Make them beautiful: real hierarchy, generous spacing, strong type, considered motion (libraries such as GSAP, ScrollTrigger, Lenis, Swiper, Lucide are allowed, see the javascript rule). Use realistic sample content from `PROJECT.md` (names, texts, numbers), never "Lorem ipsum", and no database calls. For a page part, show the part in a simple page so it can be judged in context.

Keep the frontend rules: mobile first, readable contrast, `prefers-reduced-motion` respected, `data-` attributes for JavaScript, no inline styles or scripts.

Then check it: run `uv run pytest`, start the app, and request `/design-lab/<topic>/a`, `b`, `c` (for example with `curl`) so none crashes. If browser tools (Playwright) are available, look at each option at phone (390 px) and desktop (1280 px) width and fix cut-off text, overflow, poor contrast and broken animations before showing the student.

## 4. Let the student compare

Tell them, in plain words:
- start the app: `uv run flask --app flask_template run --debug --port 8000`
- open http://localhost:8000/design-lab/<topic>/ to see A, B and C next to each other; use the **Phone / Computer** buttons, and "Open design X on its own" to try the animations full screen.
- for each option, one line: the idea and which inspiration site it comes from.

Then ask: "Which one do you like? You can also mix them, e.g. 'the layout of A with the colours of C', or ask for changes."

Iterate in small steps:
- **Tweaks** ("A but less pink", "bigger titles in B"): change that option's files, ask them to refresh.
- **Mix**: build the mix as option `a` (or overwrite the weakest option) and say which one changed.
- **None fits**: ask what is wrong with each, then make a fresh round of 3, replacing the old files.

## 5. Apply the chosen design

When the student says which one (or which mix) they want:

1. Summarise the final design in a few plain lines and confirm.
2. Write or update `DESIGN.md` from `DESIGN.template.md` (next to this file), in the student's language (translate headings, keep the structure, hex codes and code names in English): mood, inspiration sites with links, tokens, typography, layout, motion, and every library with its exact version. For a page or section, update only the parts that changed and add a short note under "Pages and sections". Ask before overwriting a whole existing file.
3. Move the chosen option into the real app:
   - its `:root` tokens into the `:root` of `flask_template/static/css/style.css` (whole look),
   - its rules into `style.css`, using `var(--token)` instead of raw colours, and class names by what things are (`.hero`, `.card`),
   - its markup into the real template (`base.html` for header, nav and footer, or `templates/<blueprint>/<page>.html`), keeping the existing Jinja variables, loops and `url_for` links instead of the sample content,
   - its JavaScript into `static/js/main.js` or `static/js/<feature>.js`, and its library tags into the template (or `base.html` if every page needs them), fonts into `base.html`'s `<head>`.
   If the real page does not exist yet, keep just the tokens and CSS and say the page will get this look when it is built (`/next`).
   Templates and static files belong to the designer; if the change touches a page a backend teammate is building, say so first.
4. Delete the lab files for this topic: `templates/design_lab/<topic>/`, `static/css/lab/<topic>-*.css`, `static/js/lab/<topic>-*.js`.
5. Run `uv run pytest`, start the app, open the real page (and look at phone and desktop width if browser tools are available). Fix anything broken.
6. Tell the student what changed, how to see it, and suggest `/save`.
