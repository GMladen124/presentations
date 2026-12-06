"""Read the presentation files in content/ and turn them into slides.

The files are Markdown written for the lecturer:
    # Presentation title
    # Глава A: ...
    ## A1. Slide title
    `track: all`
    ...the slide text...
    > **Бележки:** ...the lecturer's notes...
"""

import re
from pathlib import Path

import markdown

from flask_template import demos, ide

CONTENT_FOLDER = Path(__file__).resolve().parent.parent / "content"

SLIDE_HEADING = re.compile(r"^## (?P<code>\S+)\. (?P<title>.+)$")
CHAPTER_HEADING = re.compile(r"^# (?P<title>.+)$")
TRACK_LINE = re.compile(r"^`track: (?P<track>all|python|node)`$", re.MULTILINE)

GOAL_BAND = r'<p class="slide-goal"><span>Цел</span> <span>\1</span></p>'
GOAL_LINE = re.compile(r"<p><strong>Цел:</strong>\s*(.*?)</p>", re.DOTALL)

MARKDOWN_EXTENSIONS = ["tables", "fenced_code", "md_in_html"]

CHECK_BOX = (
    '<button type="button" class="slide-check" data-check'
    ' aria-pressed="false" aria-label="Готово"></button>'
)

# A link that picks a path: "?track=python" or "?track=node".
PICK_LINK = re.compile(r'<p><a href="\?track=(?P<track>python|node)">')

# A paragraph that is only a link with a picture: a big button to a website.
LINK_CARD = re.compile(r'<a href="(?P<href>[^"]+)"><img ')


def _render(text):
    html = markdown.markdown(text.strip(), extensions=MARKDOWN_EXTENSIONS)
    html = demos.render_demos(html)
    html = ide.render_ides(html)
    # The slide's goal ("**Цел:** ...") becomes the red strip.
    html = GOAL_LINE.sub(
        r'<p class="slide-goal"><span>Цел</span> <span>\1</span></p>', html
    )
    # A link with a picture becomes a big button; a paragraph that starts
    # with one is a row of such buttons (one or more, one per line).
    html = LINK_CARD.sub(
        r'<a class="slide-link" href="\g<href>" target="_blank" rel="noopener"><img ',
        html,
    )
    html = html.replace(
        '<p><a class="slide-link"', '<p class="slide-link-row"><a class="slide-link"'
    )
    # Links to other websites open in a new tab, so the slides stay open.
    html = html.replace('<a href="http', '<a target="_blank" rel="noopener" href="http')
    # "[Избирам Python](?track=python)" on the "Избери шаблон" slide becomes
    # the button that picks the student's path (js/deck.js).
    html = PICK_LINK.sub(
        r'<p class="slide-pick-row"><a class="slide-pick"'
        r' data-track-pick="\g<track>" href="?track=\g<track>">',
        html,
    )
    # Every code block gets a "Copy" button (added by js/copy.js).
    html = html.replace("<pre><code", "<pre data-copy><code")
    # Checkboxes in the checklists: "[ ]" becomes a box you can tick off
    # (js/checklist.js); without JavaScript it is an empty box.
    return html.replace("<li>[ ] ", "<li>" + CHECK_BOX)


def _split_notes(body):
    """Split a slide into its text and the lecturer's notes at the end.

    The notes are the last block that starts with `> **Бележки:**`.
    """
    marker = "> **Бележки:**"
    position = body.rfind(marker)
    if position == -1:
        return body, ""
    text = body[:position]
    notes = body[position + len(marker) :].strip()
    # Drop the `> ` that starts every line of the quote.
    notes = re.sub(r"^\s*>\s?", "", notes, flags=re.MULTILINE).strip()
    # The line before the next slide (`---`) is a separator, not a note.
    notes = re.sub(r"\n?-{3,}$", "", notes).strip()
    return text, notes


# Letters in the slide codes ("A2б") written with Latin letters for the link.
LATIN = str.maketrans({"б": "b", "в": "v", "г": "g", "д": "d"})


def _add_slugs(slides):
    """Give every slide a short address for its link, e.g. "a2b".

    The code of the slide is used ("A2б" -> "a2b"). When two slides share a
    code (the Python and the Node.js version), the track is added:
    "d6-python" and "d6-node".
    """
    codes = [slide["code"].lower().translate(LATIN) for slide in slides]
    for slide, code in zip(slides, codes, strict=True):
        slug = re.sub(r"[^a-z0-9]+", "-", code).strip("-")
        if codes.count(code) > 1:
            slug = f"{slug}-{slide['track']}"
        slide["slug"] = slug
        del slide["code"]


def parse_file(path):
    """Turn one content/*.md file into a presentation dict."""
    lines = path.read_text(encoding="utf8").splitlines()

    title = ""
    chapter = ""
    slides = []
    current = None
    body = []

    def save_slide():
        if current is None:
            return
        raw = "\n".join(body)
        match = TRACK_LINE.search(raw)
        track = match.group("track") if match else "all"
        raw = TRACK_LINE.sub("", raw, count=1)
        text, notes = _split_notes(raw)
        slides.append(
            {
                "code": current["code"],
                "chapter": current["chapter"],
                "title": current["title"],
                "html": _render(text),
                "notes": _render(notes) if notes else "",
                "track": track,
            }
        )

    in_code = False
    for line in lines:
        if line.startswith("```"):
            in_code = not in_code

        if not in_code and line.startswith("## "):
            match = SLIDE_HEADING.match(line)
            if match:
                save_slide()
                # Titles are plain text: `code` marks would show as backticks.
                title_text = match.group("title").replace("`", "")
                current = {
                    "chapter": chapter,
                    "title": title_text,
                    "code": match.group("code"),
                }
                body = []
                continue

        if not in_code and line.startswith("# "):
            save_slide()
            current = None
            body = []
            heading = CHAPTER_HEADING.match(line).group("title")
            if not title:
                title = heading
            else:
                chapter = heading
            continue

        if current is not None:
            body.append(line)

    save_slide()
    _add_slugs(slides)
    return {
        "slug": path.stem,
        "title": title,
        "slides": slides,
    }


def read_all():
    """Return every presentation in content/, in file-name order."""
    return [parse_file(path) for path in sorted(CONTENT_FOLDER.glob("*.md"))]
