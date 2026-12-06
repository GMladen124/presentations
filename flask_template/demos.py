"""Turn ```demo blocks in the slide text into small animated screens.

A demo shows, step by step, what the student should do and see:

    ```demo
    title: Mac
    prompt: maria@mac ~ %
    keys: Cmd + Space
    search: Terminal
    keys: Enter
    open: Terminal
    type: pwd
    output: /Users/maria
    ```

`close:` hides the window and clears it; a later `open:` brings it back
empty. If the window is used before any `open:`, it is on screen from the
start (for example a terminal that is already open).

Every line after `title`/`prompt` is one step. A step can get a short
note after " | ". Lines of output in a row are one step.
The page works without JavaScript: it shows the finished screen and the
list of steps; js/demo.js plays the steps in a loop.
"""

import html
import re

DEMO_BLOCK = re.compile(
    r'<pre><code class="language-demo">(?P<body>.*?)</code></pre>', re.DOTALL
)
STEP_KINDS = ("keys", "search", "open", "close", "type", "output")
WINDOW_KINDS = ("open", "close", "type", "output")
SETTINGS = ("title", "prompt")


def _keys_html(keys):
    caps = [f"<kbd>{html.escape(key.strip())}</kbd>" for key in keys.split("+")]
    return " + ".join(caps)


def _caption(kind, value):
    if kind == "keys":
        return f"Натисни {_keys_html(value)}"
    if kind == "search":
        return f"Напиши <code>{html.escape(value)}</code>"
    if kind == "open":
        return f"Отваря се <b>{html.escape(value)}</b>"
    if kind == "close":
        return f"Затвори <b>{html.escape(value)}</b>"
    if kind == "type":
        return f"Напиши <code>{html.escape(value)}</code> и натисни <kbd>Enter</kbd>"
    return f"Виждаш <code>{html.escape(value)}</code>"


def _typed(text):
    return f'<span class="demo-typed" data-typed>{html.escape(text)}</span>'


def _note(text):
    return f' <span class="demo-note">{html.escape(text)}</span>' if text else ""


def parse_demo(text):
    """Read the lines of one demo block into settings and steps."""
    settings = {"title": "", "prompt": "$"}
    steps = []
    for raw in text.strip().splitlines():
        name, _, rest = raw.partition(":")
        name = name.strip().lower()
        value, _, caption = rest.partition(" | ")
        value, caption = value.strip(), caption.strip()
        if name in SETTINGS:
            settings[name] = value
        elif name in STEP_KINDS:
            if name == "output" and steps and steps[-1]["kind"] == "output":
                steps[-1]["lines"].append(value)
                continue
            steps.append(
                {
                    "kind": name,
                    "value": value,
                    "lines": [value],
                    "caption": _caption(name, value) + _note(caption),
                }
            )
    return settings, steps


def _window_html(settings, steps):
    title = next((s["value"] for s in steps if s["kind"] == "open"), "Терминал")
    # The window waits for its first `open:` step, unless it is used before that.
    first = next((i for i, s in enumerate(steps) if s["kind"] in WINDOW_KINDS), "")
    open_index = first if first != "" and steps[first]["kind"] == "open" else ""
    prompt = html.escape(settings["prompt"])
    body = []
    for index, step in enumerate(steps):
        if step["kind"] == "type":
            body.append(
                f'<p class="demo-line" data-line data-step="{index}">'
                f'<span class="demo-prompt">{prompt}</span> '
                f"{_typed(step['value'])}</p>"
            )
        elif step["kind"] == "output":
            lines = "".join(
                f'<p class="demo-out" data-out>{html.escape(line)}</p>'
                for line in step["lines"]
            )
            body.append(
                f'<div class="demo-output" data-output data-step="{index}">'
                f"{lines}</div>"
            )
    body.append(
        '<p class="demo-line demo-line-idle">'
        f'<span class="demo-prompt">{prompt}</span> '
        '<span class="demo-caret"></span></p>'
    )
    return (
        f'<div class="demo-window" data-step="{open_index}" data-window>'
        '<div class="demo-window-bar"><i></i><i></i><i></i>'
        f"<span>{html.escape(title)}</span></div>"
        f'<div class="demo-window-body" data-window-body>{"".join(body)}</div></div>'
    )


def render_demo(text):
    """Return the HTML of one demo: a mini screen and the list of steps."""
    settings, steps = parse_demo(text)
    screen = []
    for index, step in enumerate(steps):
        if step["kind"] == "search":
            screen.append(
                f'<div class="demo-search" data-search data-step="{index}">'
                '<span class="demo-search-icon"></span>'
                f"{_typed(step['value'])}</div>"
            )
    has_window = any(s["kind"] in WINDOW_KINDS for s in steps)
    if has_window:
        screen.append(_window_html(settings, steps))
    for index, step in enumerate(steps):
        if step["kind"] == "keys":
            keys = _keys_html(step["value"])
            screen.append(
                f'<div class="demo-keys" data-keys data-step="{index}">{keys}</div>'
            )

    items = "".join(
        f'<li data-step="{index}" data-kind="{step["kind"]}">{step["caption"]}</li>'
        for index, step in enumerate(steps)
    )
    title = (
        f'<figcaption class="demo-title">{html.escape(settings["title"])}</figcaption>'
        if settings["title"]
        else ""
    )
    return (
        f'<figure class="demo" data-demo>{title}'
        '<div class="demo-screen" data-demo-screen aria-hidden="true">'
        f"{''.join(screen)}</div>"
        f'<ol class="demo-steps" data-demo-steps>{items}</ol></figure>'
    )


def render_demos(page_html):
    """Replace every ```demo block; demos next to each other share one row."""

    def replace(match):
        return render_demo(html.unescape(match.group("body")))

    page_html = DEMO_BLOCK.sub(replace, page_html)
    # Group demos that follow each other into one row.
    return re.sub(
        r"((?:<figure class=\"demo\" data-demo>.*?</figure>\s*)+)",
        lambda m: f'<div class="demo-row">{m.group(1).strip()}</div>\n',
        page_html,
        flags=re.DOTALL,
    )
