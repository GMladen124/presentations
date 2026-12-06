from flask_template import content, ide


def test_ide_parts_are_read_in_order():
    title, spots = ide.parse_ide(
        "title: VS Code\nterminal: Inside | no other window\nexplorer: Folder\n"
    )
    assert title == "VS Code"
    assert [spot["area"] for spot in spots] == ["terminal", "explorer"]
    assert spots[0]["note"] == "no other window"


def test_numbers_match_between_picture_and_list():
    html = ide.render_ide("terminal: Inside\nexplorer: Folder\n")
    assert (
        '<div class="ide-panel" data-area="terminal"><span class="ide-badge">1' in html
    )
    assert 'data-area="explorer"><span class="ide-badge">2' in html
    assert html.count("<li ") == 2
    # Parts that are not explained have no number.
    assert 'data-area="code"' not in html


def test_ide_text_is_escaped():
    html = ide.render_ide("title: <b>x</b>\ncode: <script>\n")
    assert "<b>x</b>" not in html
    assert "&lt;script&gt;" in html


def test_ide_block_in_a_slide(tmp_path):
    path = tmp_path / "test.md"
    path.write_text(
        "# Заглавие\n\n## A1. Слайд\n`track: all`\n\nТекст.\n\n"
        "```ide\nexplorer: Папката\n```\n",
        encoding="utf8",
    )
    html = content.parse_file(path)["slides"][0]["html"]
    assert "data-ide>" in html
    assert "language-ide" not in html


def test_ide_note_shows_keys():
    html = ide.render_ide("code: Save | `Ctrl + S` <now>\n")
    assert "<kbd>Ctrl + S</kbd> &lt;now&gt;" in html
