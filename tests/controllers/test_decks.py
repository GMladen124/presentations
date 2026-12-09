import re


def test_index_shows_the_presentations(app, client):
    app.test_cli_runner().invoke(args=["seed-db"])
    response = client.get("/")
    assert response.status_code == 200
    assert "Избери презентация".encode() in response.data
    assert "Част 1: локалната среда".encode() in response.data


def test_index_works_without_data(client):
    response = client.get("/")
    assert response.status_code == 200
    assert "Избери презентация".encode() in response.data


def test_show_a_presentation(app, client):
    app.test_cli_runner().invoke(args=["seed-db"])
    response = client.get("/presentation/01-sreda-git-i-proekt")
    assert response.status_code == 200
    assert "Добре дошли".encode() in response.data
    assert b"slide-title" in response.data


def test_show_unknown_presentation_is_404(client):
    assert client.get("/presentation/nope").status_code == 404


DECK = "/presentation/01-sreda-git-i-proekt"


def _track_of_deck(html):
    return re.search(r'data-deck data-track="(\w+)"', html).group(1)


def _total(html):
    return int(re.search(r"<span data-total>(\d+)</span>", html).group(1))


def test_without_a_path_only_the_common_slides_are_counted(app, client):
    """Before a path is picked the arrows skip the Python and Node.js slides."""
    app.test_cli_runner().invoke(args=["seed-db"])
    html = client.get(DECK).get_data(as_text=True)
    assert _track_of_deck(html) == "all"
    assert html.count('data-track="all"') - 1 == _total(html)


def test_show_a_track_in_the_address(app, client):
    """?track=python picks the Python path and adds its slides to the count."""
    app.test_cli_runner().invoke(args=["seed-db"])
    common = _total(client.get(DECK).get_data(as_text=True))
    html = client.get(f"{DECK}?track=python").get_data(as_text=True)
    assert _track_of_deck(html) == "python"
    assert _total(html) == common + html.count('data-track="python"') - 1


def test_picking_a_path_is_remembered(app, client):
    app.test_cli_runner().invoke(args=["seed-db"])
    response = client.get(f"{DECK}/c1?track=node")
    assert any("track=node" in c for c in response.headers.getlist("Set-Cookie"))
    # The next visit, without ?track=, still shows the Node.js path.
    html = client.get(DECK).get_data(as_text=True)
    assert _track_of_deck(html) == "node"


def test_the_path_can_be_changed(app, client):
    app.test_cli_runner().invoke(args=["seed-db"])
    client.get(f"{DECK}?track=node")
    client.get(f"{DECK}?track=python")
    assert _track_of_deck(client.get(DECK).get_data(as_text=True)) == "python"


def test_show_an_unknown_track_shows_only_the_common_slides(app, client):
    app.test_cli_runner().invoke(args=["seed-db"])
    response = client.get(f"{DECK}?track=java")
    assert _track_of_deck(response.get_data(as_text=True)) == "all"
    assert "Set-Cookie" not in response.headers


def test_the_choose_slide_has_buttons_for_both_paths(app, client):
    app.test_cli_runner().invoke(args=["seed-db"])
    html = client.get(f"{DECK}/c1").get_data(as_text=True)
    assert 'data-track-pick="python" href="?track=python"' in html
    assert 'data-track-pick="node" href="?track=node"' in html


def test_the_top_bar_links_back_to_the_choice(app, client):
    app.test_cli_runner().invoke(args=["seed-db"])
    html = client.get(DECK).get_data(as_text=True)
    assert f'data-track-link\n                   href="{DECK}/c1"' in html


def _visible_titles(html):
    """Titles of the slides that are not hidden (the one on screen)."""
    articles = re.findall(r"<article(.*?)</article>", html, re.DOTALL)
    return [a for a in articles if "hidden" not in a.split(">", 1)[0]]


def test_a_slide_link_opens_that_slide(app, client):
    app.test_cli_runner().invoke(args=["seed-db"])
    response = client.get(f"{DECK}/a3")
    assert response.status_code == 200
    visible = _visible_titles(response.get_data(as_text=True))
    assert len(visible) == 1
    assert "Златното правило" in visible[0]


def test_without_a_slide_the_first_one_is_on_screen(app, client):
    app.test_cli_runner().invoke(args=["seed-db"])
    visible = _visible_titles(client.get(DECK).get_data(as_text=True))
    assert len(visible) == 1
    assert "Добре дошли" in visible[0]


def test_every_slide_carries_its_own_link(app, client):
    app.test_cli_runner().invoke(args=["seed-db"])
    response = client.get(DECK)
    assert f'data-url="{DECK}/a2b"'.encode() in response.data


def test_a_link_to_a_node_slide_opens_the_node_track(app, client):
    app.test_cli_runner().invoke(args=["seed-db"])
    response = client.get(f"{DECK}/c4")
    assert response.status_code == 200
    visible = _visible_titles(response.get_data(as_text=True))
    assert "Node.js: инсталиране" in visible[0]
    assert _track_of_deck(response.get_data(as_text=True)) == "node"


def test_unknown_slide_is_404(app, client):
    app.test_cli_runner().invoke(args=["seed-db"])
    assert client.get(f"{DECK}/zz9").status_code == 404


def test_all_slides_come_with_one_page(app, client):
    """The arrows only show another slide; no new page is needed."""
    app.test_cli_runner().invoke(args=["seed-db"])
    html = client.get(DECK).get_data(as_text=True)
    assert html.count("data-slide") > 10
    assert len(_visible_titles(html)) == 1
    assert 'data-dir="1"' in html and "<a " not in html.split("deck-footer")[1]


def test_the_deck_opens_on_the_last_slide_seen(app, client):
    """Open a slide, then the plain link: the deck goes back to that slide."""
    app.test_cli_runner().invoke(args=["seed-db"])
    client.get(f"{DECK}/a3")
    visible = _visible_titles(client.get(DECK).get_data(as_text=True))
    assert len(visible) == 1
    assert "Златното правило" in visible[0]


def test_the_last_slide_is_remembered_per_presentation(app, client):
    app.test_cli_runner().invoke(args=["seed-db"])
    response = client.get(f"{DECK}/a3")
    cookies = response.headers.getlist("Set-Cookie")
    assert any("slide_01-sreda-git-i-proekt=a3" in c for c in cookies)


def test_a_forgotten_last_slide_opens_the_first_one(app, client):
    """A remembered slide that no longer exists is ignored."""
    app.test_cli_runner().invoke(args=["seed-db"])
    client.set_cookie("slide_01-sreda-git-i-proekt", "zz9")
    visible = _visible_titles(client.get(DECK).get_data(as_text=True))
    assert "Добре дошли" in visible[0]


def test_a_last_slide_off_the_path_opens_the_first_one(app, client):
    """A Node.js slide is not reopened after the student picked Python."""
    app.test_cli_runner().invoke(args=["seed-db"])
    client.set_cookie("slide_01-sreda-git-i-proekt", "c4")
    client.set_cookie("track", "python")
    html = client.get(DECK).get_data(as_text=True)
    assert "Добре дошли" in _visible_titles(html)[0]
    assert _track_of_deck(html) == "python"


READ = "/read/01-sreda-git-i-proekt"


def test_read_shows_every_slide_with_contents(app, client):
    """Reading mode: one long page, the contents link to every slide on it."""
    app.test_cli_runner().invoke(args=["seed-db"])
    html = client.get(READ).get_data(as_text=True)
    assert "Съдържание" in html
    assert "Добре дошли" in html
    sections = re.findall(r'<section class="reading-slide" id="slide-([\w-]+)"', html)
    assert sections
    for slug in sections:
        assert f'href="#slide-{slug}"' in html
        assert f'href="{DECK}/{slug}"' in html


def test_read_shows_only_the_slides_of_the_path(app, client):
    app.test_cli_runner().invoke(args=["seed-db"])
    common = client.get(READ).get_data(as_text=True)
    python = client.get(f"{READ}?track=python").get_data(as_text=True)
    assert len(_reading_slugs(python)) > len(_reading_slugs(common))
    assert 'data-reading data-track="python"' in python
    # The path picked here is remembered for the deck too.
    assert _track_of_deck(client.get(DECK).get_data(as_text=True)) == "python"


def test_read_unknown_presentation_is_404(client):
    assert client.get("/read/nope").status_code == 404


def test_deck_links_to_reading_mode(app, client):
    app.test_cli_runner().invoke(args=["seed-db"])
    assert f'href="{READ}"'.encode() in client.get(DECK).data


SECOND = "02-ai-i-claude-code"


def test_index_links_to_both_presentations_in_order(app, client):
    app.test_cli_runner().invoke(args=["seed-db"])
    html = client.get("/").get_data(as_text=True)
    first = html.index('href="/presentation/01-sreda-git-i-proekt"')
    second = html.index(f'href="/presentation/{SECOND}"')
    assert first < second


def test_the_second_presentation_opens_like_the_first(app, client):
    """Deck, own slide links, reading mode and the last slide all work."""
    app.test_cli_runner().invoke(args=["seed-db"])
    html = client.get(f"/presentation/{SECOND}").get_data(as_text=True)
    assert "AI помощникът Claude Code" in _visible_titles(html)[0]
    assert _total(html) > 1

    response = client.get(f"/presentation/{SECOND}/b2")
    assert "Ключът" in _visible_titles(response.get_data(as_text=True))[0]
    cookies = response.headers.getlist("Set-Cookie")
    assert any(f"slide_{SECOND}=b2" in c for c in cookies)
    # The first presentation still opens on its own first slide.
    first = client.get(DECK).get_data(as_text=True)
    assert "Добре дошли" in _visible_titles(first)[0]

    reading = client.get(f"/read/{SECOND}").get_data(as_text=True)
    assert "Съдържание" in reading
    assert f'href="/presentation/{SECOND}/b2"' in reading


def _seeded_slides(app):
    """Every presentation slug with its slides, straight from the database."""
    from flask_template.models import presentations, slides

    app.test_cli_runner().invoke(args=["seed-db"])
    with app.app_context():
        return [
            (p["slug"], slides.get_all_for_presentation(p["id"]))
            for p in presentations.get_all()
        ]


def test_every_slide_link_opens_exactly_that_slide(app, client):
    """Walk every slide of both presentations through its own link."""
    for deck, deck_slides in _seeded_slides(app):
        for slide in deck_slides:
            url = f"/presentation/{deck}/{slide['slug']}"
            response = client.get(url)
            assert response.status_code == 200, url
            html = response.get_data(as_text=True)
            visible = _visible_titles(html)
            assert len(visible) == 1, url
            assert f'data-url="{url}"' in visible[0], url
            # The slide is on the path the deck now shows.
            assert slide["track"] in ("all", _track_of_deck(html)), url


def _reading_slugs(html):
    """The slides reading mode shows (the other path's come hidden)."""
    sections = re.findall(
        r'<section class="reading-slide" id="slide-([\w-]+)"'
        r' data-track="\w+"\s*(hidden)?',
        html,
    )
    return {slug for slug, hidden in sections if not hidden}


def test_read_filters_the_slides_by_path(app, client):
    """Reading mode: each path shows the common slides and only its own."""
    for deck, deck_slides in _seeded_slides(app):
        by_track = {"all": set(), "python": set(), "node": set()}
        for slide in deck_slides:
            by_track[slide["track"]].add(slide["slug"])
        for track in ("python", "node"):
            client.set_cookie("track", track)
            shown = _reading_slugs(client.get(f"/read/{deck}").get_data(as_text=True))
            assert shown == by_track["all"] | by_track[track], (deck, track)
        client.delete_cookie("track")
        shown = _reading_slugs(client.get(f"/read/{deck}").get_data(as_text=True))
        assert shown == by_track["all"], deck


def test_every_page_opens_on_every_path(app, client):
    """Deck and reading mode of both presentations, with each path."""
    for deck, _ in _seeded_slides(app):
        for track in ("", "python", "node"):
            for url in (f"/presentation/{deck}", f"/read/{deck}"):
                response = client.get(f"{url}?track={track}")
                assert response.status_code == 200, (url, track)


def test_index_has_one_qr_code_of_the_site(client):
    """The start screen has one QR button and the code of the site's address."""
    html = client.get("/").get_data(as_text=True)
    assert html.count('class="picker-qr"') == 1
    assert html.count('<svg xmlns="http://www.w3.org/2000/svg"') == 1
    assert 'class="qr-url">http://localhost/<' in html


def test_search_index_has_every_slide_as_json(app, client):
    """js/search.js searches this list in the browser."""
    for_tracks = _seeded_slides(app)
    data = client.get("/search-index.json").get_json()
    assert data["min_length"] == 2
    assert len(data["slides"]) == sum(len(s) for _, s in for_tracks)
    first = data["slides"][0]
    assert first["presentation"].startswith("Част 1: локалната среда")
    assert first["track"] == "all"
    assert "<" not in first["text"]
    # The link opens a slide that exists.
    assert client.get(first["url"]).status_code == 200


def test_search_index_marks_the_path_of_each_slide(app, client):
    app.test_cli_runner().invoke(args=["seed-db"])
    tracks = {s["track"] for s in client.get("/search-index.json").get_json()["slides"]}
    assert tracks == {"all", "python", "node"}


def test_search_index_without_data_is_empty(client):
    assert client.get("/search-index.json").get_json()["slides"] == []


def test_deck_without_a_slide_in_the_link_can_resume_in_the_browser(app, client):
    """The saved copy has no cookies on the server: js/deck.js picks the last slide."""
    app.test_cli_runner().invoke(args=["seed-db"])
    assert "data-resume" in client.get(DECK).get_data(as_text=True)
    assert "data-resume" not in client.get(f"{DECK}/a3").get_data(as_text=True)


def test_index_lists_search_results_without_javascript(app, client):
    app.test_cli_runner().invoke(args=["seed-db"])
    html = client.get("/?q=commit").get_data(as_text=True)
    assert 'class="search-hit"' in html
    assert "<mark>" in html


def test_index_says_when_nothing_is_found(app, client):
    app.test_cli_runner().invoke(args=["seed-db"])
    html = client.get("/?q=zzqqxx").get_data(as_text=True)
    assert "Няма слайдове с „zzqqxx“." in html


def test_read_has_the_search_field(app, client):
    """Reading mode has the search field; without JavaScript it stays on the page."""
    app.test_cli_runner().invoke(args=["seed-db"])
    html = client.get(READ).get_data(as_text=True)
    assert "data-search-input" in html
    assert f'action="{READ}"' in html


def test_read_lists_search_results_without_javascript(app, client):
    app.test_cli_runner().invoke(args=["seed-db"])
    html = client.get(f"{READ}?q=commit").get_data(as_text=True)
    assert 'class="search-hit"' in html
    assert "<mark>" in html
    # The slides are still on the page under the results.
    assert 'class="reading-slide"' in html
