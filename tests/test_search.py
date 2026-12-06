from flask_template import search


def _slide(title, html, slug="a1"):
    return {
        "title": title,
        "html": html,
        "slug": slug,
        "presentation_slug": "deck",
        "presentation_title": "Част 1",
    }


def test_slide_text_drops_tags_and_hidden_parts():
    html = (
        "<p>Напиши <code>git</code></p>"
        '<div aria-hidden="true"><p>скрито</p></div><p>край</p>'
    )
    assert search.slide_text(html) == "Напиши git край"


def test_slide_text_keeps_punctuation_next_to_bold_words():
    assert search.slide_text("<p><strong>какво</strong>, кой</p><p>и</p>") == (
        "какво, кой и"
    )


def test_find_ignores_case_also_in_cyrillic():
    found = search.find([_slide("Терминалът", "<p>Отвори ТЕРМИНАЛА.</p>")], "терминал")
    assert len(found) == 1
    assert {"text": "ТЕРМИНАЛ", "match": True} in found[0]["snippet"]
    assert {"text": "Терминал", "match": True} in found[0]["title"]


def test_find_matches_text_not_tag_names():
    assert (
        search.find([_slide("Едно", '<div class="slide-x"><p>текст</p></div>')], "div")
        == []
    )


def test_find_needs_two_letters():
    assert search.find([_slide("Git", "<p>git</p>")], "g") == []


def test_snippet_is_cut_around_the_word():
    text = " ".join(["дума"] * 40) + " commit " + " ".join(["дума"] * 40)
    cut = search.snippet(text, "commit")
    assert cut.startswith("…") and cut.endswith("…")
    assert "commit" in cut
    assert len(cut) < len(text)
