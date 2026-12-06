import re

from flask_template import content


def test_reads_every_presentation_file():
    presentations = content.read_all()
    assert len(presentations) >= 1
    first = presentations[0]
    assert first["title"]
    assert first["slides"], "a presentation without slides"
    for slide in first["slides"]:
        for key in ("chapter", "title", "html", "notes", "track"):
            assert key in slide


def test_slide_keeps_its_track():
    slides = content.read_all()[0]["slides"]
    assert {slide["track"] for slide in slides} <= {"all", "python", "node"}
    assert "python" in {slide["track"] for slide in slides}


def test_notes_are_separate_from_the_text(tmp_path):
    path = tmp_path / "test.md"
    path.write_text(
        "# Заглавие\n\n# Глава A: Основи\n\n"
        "## A1. Първи слайд\n`track: all`\n\n"
        "Текстът на слайда.\n\n"
        "> **Бележки:** Това е за лектора.\n\n---\n",
        encoding="utf8",
    )
    presentation = content.parse_file(path)
    assert presentation["title"] == "Заглавие"
    slide = presentation["slides"][0]
    assert slide["chapter"] == "Глава A: Основи"
    assert slide["title"] == "Първи слайд"
    assert "Текстът на слайда" in slide["html"]
    assert "Бележки" not in slide["html"]
    assert "Това е за лектора" in slide["notes"]
    assert "---" not in slide["notes"]


def test_tables_become_html(tmp_path):
    path = tmp_path / "test.md"
    path.write_text(
        "# Заглавие\n\n## A1. Слайд\n`track: all`\n\n"
        "| Какво | Как |\n|---|---|\n| Терминал | Ctrl + ` |\n",
        encoding="utf8",
    )
    html = content.parse_file(path)["slides"][0]["html"]
    assert "<table>" in html
    assert "<td>Терминал</td>" in html


def test_code_blocks_do_not_start_slides(tmp_path):
    path = tmp_path / "test.md"
    path.write_text(
        "# Заглавие\n\n## A1. Слайд\n`track: all`\n\n"
        "```bash\n# not a heading\n## also not\n```\n",
        encoding="utf8",
    )
    presentation = content.parse_file(path)
    assert len(presentation["slides"]) == 1
    assert "not a heading" in presentation["slides"][0]["html"]


def test_link_with_picture_and_copy_buttons(tmp_path):
    path = tmp_path / "test.md"
    path.write_text(
        "# Заглавие\n\n## A1. Слайд\n`track: all`\n\nТекст.\n\n"
        "[![](/static/img/logo.png) example.com](https://example.com)\n\n"
        '<div class="slide-options" markdown>\n\n'
        "```\nwinget install x\n```\n\n</div>\n",
        encoding="utf8",
    )
    html = content.parse_file(path)["slides"][0]["html"]
    assert '<a class="slide-link" href="https://example.com"' in html
    assert '<div class="slide-options">' in html
    assert "<pre data-copy><code>winget install x" in html


def test_two_links_with_pictures_share_one_row(tmp_path):
    path = tmp_path / "test.md"
    path.write_text(
        "# Заглавие\n\n## A1. Слайд\n`track: all`\n\nТекст.\n\n"
        "[![](/static/img/a.png) a.com](https://a.com)\n"
        "[![](/static/img/b.png) b.com](https://b.com)\n",
        encoding="utf8",
    )
    html = content.parse_file(path)["slides"][0]["html"]
    assert html.count('<p class="slide-link-row">') == 1
    assert html.count('class="slide-link"') == 2


def test_links_to_other_websites_open_in_a_new_tab(tmp_path):
    path = tmp_path / "test.md"
    path.write_text(
        "# Заглавие\n\n## A1. Слайд\n`track: all`\n\n[сайт](https://example.com)\n",
        encoding="utf8",
    )
    html = content.parse_file(path)["slides"][0]["html"]
    assert '<a target="_blank" rel="noopener" href="https://example.com">' in html


def test_slide_titles_drop_code_backticks(tmp_path):
    """A title like "Програмата `gh`" is shown without the backticks."""
    path = tmp_path / "test.md"
    path.write_text(
        "# Deck\n\n# Глава A\n\n## A1. Програмата `gh`\n`track: all`\n\nText\n",
        encoding="utf8",
    )
    presentation = content.parse_file(path)
    assert presentation["slides"][0]["title"] == "Програмата gh"


def test_checklist_items_get_a_box(tmp_path):
    """A "- [ ]" item becomes a box you can tick off."""
    path = tmp_path / "deck.md"
    path.write_text(
        "# Deck\n\n## A1. Слайд\n`track: all`\n\n- [ ] `git --version`\n",
        encoding="utf8",
    )
    html = content.parse_file(path)["slides"][0]["html"]
    assert 'class="slide-check" data-check' in html
    assert "[ ]" not in html


def test_every_slide_has_a_unique_short_address():
    for presentation in content.read_all():
        slugs = [slide["slug"] for slide in presentation["slides"]]
        assert len(slugs) == len(set(slugs)), presentation["slug"]
        assert all(re.fullmatch(r"[a-z0-9-]+", slug) for slug in slugs)


def test_the_python_and_node_versions_get_the_track_in_the_address():
    first = content.read_all()[0]
    slugs = [slide["slug"] for slide in first["slides"]]
    assert "a2b" in slugs
    assert "d6-python" in slugs and "d6-node" in slugs


def test_a_track_link_becomes_a_pick_button(tmp_path):
    path = tmp_path / "test.md"
    path.write_text(
        "# Заглавие\n\n## C1. Избери\n`track: all`\n\n"
        "[Избирам Python](?track=python)\n",
        encoding="utf8",
    )
    html = content.parse_file(path)["slides"][0]["html"]
    assert 'class="slide-pick" data-track-pick="python" href="?track=python"' in html
    assert 'target="_blank"' not in html
