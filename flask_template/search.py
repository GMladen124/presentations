"""Find a word in the slides and cut a short snippet around it.

Slides are stored as HTML; the search looks at the slide title and the text
a reader sees (tags and the hidden demo screens are left out). Upper and
lower case do not matter, also for Cyrillic.
"""

import re
from html.parser import HTMLParser

MIN_LENGTH = 2
MAX_RESULTS = 30
# How many characters of text to keep on each side of the word.
CONTEXT = 60

VOID_TAGS = {"br", "hr", "img", "input", "meta", "link", "source", "wbr"}
# Tags inside a line of text; any other tag starts a new line (a space in the text).
INLINE_TAGS = {"a", "b", "code", "em", "i", "kbd", "mark", "small", "span", "strong"}


class _TextParser(HTMLParser):
    """Collect the visible text of an HTML fragment."""

    def __init__(self):
        super().__init__()
        self.parts = []
        self.hidden_depth = 0

    def handle_starttag(self, tag, attrs):
        if tag not in INLINE_TAGS:
            self.parts.append(" ")
        if tag in VOID_TAGS:
            return
        if self.hidden_depth or dict(attrs).get("aria-hidden") == "true":
            self.hidden_depth += 1

    def handle_endtag(self, tag):
        if tag not in INLINE_TAGS:
            self.parts.append(" ")
        if tag not in VOID_TAGS and self.hidden_depth:
            self.hidden_depth -= 1

    def handle_data(self, data):
        if not self.hidden_depth:
            self.parts.append(data)


def slide_text(html):
    """Return the visible text of a slide's HTML, on one line."""
    parser = _TextParser()
    parser.feed(html)
    parser.close()
    return " ".join("".join(parser.parts).split())


def highlight(text, word):
    """Split `text` into pieces: [{"text": ..., "match": True/False}, ...]."""
    pieces = []
    pattern = re.compile(re.escape(word), re.IGNORECASE)
    start = 0
    for found in pattern.finditer(text):
        if found.start() > start:
            pieces.append({"text": text[start : found.start()], "match": False})
        pieces.append({"text": found.group(), "match": True})
        start = found.end()
    if start < len(text):
        pieces.append({"text": text[start:], "match": False})
    return pieces


def snippet(text, word):
    """Return a short piece of `text` around the first `word`, with "…" at cut ends."""
    found = re.search(re.escape(word), text, re.IGNORECASE)
    if found is None:
        cut = text[: CONTEXT * 2]
        return cut + ("…" if len(text) > len(cut) else "")
    start = max(0, found.start() - CONTEXT)
    end = min(len(text), found.end() + CONTEXT)
    # Do not cut a word in half.
    if start > 0:
        space = text.find(" ", start, found.start())
        start = space + 1 if space != -1 else start
    if end < len(text):
        space = text.rfind(" ", found.end(), end)
        end = space if space != -1 else end
    return (
        ("…" if start > 0 else "") + text[start:end] + ("…" if end < len(text) else "")
    )


def find(slides, word):
    """Return the slides whose title or text contains `word`, as plain dicts.

    `slides` are rows with title, html, slug, presentation_slug and
    presentation_title. Each result has the presentation's title, the
    slide's title and a snippet, both split into highlighted pieces.
    """
    word = " ".join(word.split())
    if len(word) < MIN_LENGTH:
        return []
    needle = word.casefold()
    results = []
    for slide in slides:
        text = slide_text(slide["html"])
        if needle not in slide["title"].casefold() and needle not in text.casefold():
            continue
        results.append(
            {
                "presentation": slide["presentation_title"],
                "presentation_slug": slide["presentation_slug"],
                "slug": slide["slug"],
                "title": highlight(slide["title"], word),
                "snippet": highlight(snippet(text, word), word),
            }
        )
        if len(results) == MAX_RESULTS:
            break
    return results
