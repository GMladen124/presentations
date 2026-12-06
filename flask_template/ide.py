"""Turn ```ide blocks in the slide text into a labelled picture of VS Code.

The picture is always the same small VS Code window (files on the left,
code in the middle, a terminal at the bottom). The block names which parts
get a numbered label, in the order they are explained:

    ```ide
    title: app.py - my-project - VS Code
    explorer: The whole project folder | not just one file
    code: Coloured code | easy to read
    error: Mistakes are underlined
    terminal: The terminal is inside
    extensions: Extensions | for every language
    ```

Each part gets a number on the picture and the same number in the list
under it. In the note, `Ctrl + S` (in backticks) is shown as keyboard keys.
js/ide.js lights the parts up one after another.
"""

import html
import re

IDE_BLOCK = re.compile(
    r'<pre><code class="language-ide">(?P<body>.*?)</code></pre>', re.DOTALL
)
AREAS = ("explorer", "code", "error", "terminal", "extensions", "palette")


def parse_ide(text):
    """Read one ide block into its title and the list of labelled parts."""
    title = "VS Code"
    spots = []
    for raw in text.strip().splitlines():
        name, _, rest = raw.partition(":")
        name = name.strip().lower()
        label, _, note = rest.partition(" | ")
        if name == "title":
            title = rest.strip()
        elif name in AREAS:
            spots.append({"area": name, "label": label.strip(), "note": note.strip()})
    return title, spots


def _badge(numbers, area):
    if area not in numbers:
        return ""
    return f'<span class="ide-badge">{numbers[area]}</span>'


def _attrs(numbers, area):
    """Mark a part of the window that has a label, so it can light up."""
    return f' data-area="{area}"' if area in numbers else ""


def _window(title, numbers):
    def part(area):
        return _attrs(numbers, area), _badge(numbers, area)

    explorer, explorer_badge = part("explorer")
    code, code_badge = part("code")
    error, error_badge = part("error")
    terminal, terminal_badge = part("terminal")
    extensions, extensions_badge = part("extensions")
    palette, palette_badge = part("palette")
    return (
        '<div class="ide-window" data-ide-window aria-hidden="true">'
        f'<div class="ide-bar"><i></i><i></i><i></i>'
        f'<span class="ide-palette"{palette}>{palette_badge}'
        f"{html.escape(title)}</span></div>"
        '<div class="ide-main">'
        '<div class="ide-activity">'
        '<span class="ide-icon ide-icon-files"></span>'
        '<span class="ide-icon ide-icon-search"></span>'
        f'<span class="ide-icon ide-icon-extensions"{extensions}>'
        f"{extensions_badge}</span></div>"
        f'<div class="ide-explorer"{explorer}>{explorer_badge}'
        "<b>MY-PROJECT</b>"
        '<span class="ide-folder">static</span>'
        '<span class="ide-folder">templates</span>'
        '<span class="ide-file is-open">app.py</span>'
        '<span class="ide-file">README.md</span></div>'
        '<div class="ide-editor">'
        '<div class="ide-tab">app.py</div>'
        f'<div class="ide-code"{code}>{code_badge}'
        "<p><em>from</em> flask <em>import</em> Flask</p>"
        "<p>&nbsp;</p>"
        "<p>app = <b>Flask</b>(__name__)</p>"
        "<p>&nbsp;</p>"
        "<p><u>@app.route</u>(<s>&quot;/&quot;</s>)</p>"
        "<p><em>def</em> <b>home</b>():</p>"
        f'<p class="ide-error-line"{error}>{error_badge}'
        '<span class="ide-squiggle">retrun</span> '
        "<s>&quot;Здравей!&quot;</s></p>"
        "</div></div></div>"
        f'<div class="ide-panel"{terminal}>{terminal_badge}'
        "<b>TERMINAL</b>"
        '<p><span class="demo-prompt">$</span> git status</p>'
        "<p>On branch main</p></div>"
        "</div>"
    )


def _note(note):
    """Escape the note and show `backticked` text as keyboard keys."""
    return re.sub(r"`([^`]+)`", r"<kbd>\1</kbd>", html.escape(note))


def render_ide(text):
    """Return the HTML of one ide block: the window and the numbered list."""
    title, spots = parse_ide(text)
    numbers = {spot["area"]: index + 1 for index, spot in enumerate(spots)}
    items = "".join(
        f'<li data-area="{spot["area"]}"><b>{html.escape(spot["label"])}</b>'
        + (
            f' <span class="demo-note">{_note(spot["note"])}</span>'
            if spot["note"]
            else ""
        )
        + "</li>"
        for spot in spots
    )
    return (
        f'<figure class="ide" data-ide>{_window(title, numbers)}'
        f'<ol class="ide-spots" data-ide-spots>{items}</ol></figure>'
    )


def render_ides(page_html):
    """Replace every ```ide block in the slide HTML."""
    return IDE_BLOCK.sub(
        lambda match: render_ide(html.unescape(match.group("body"))), page_html
    )
