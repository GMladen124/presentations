from flask_template import content
from flask_template.models import presentations

SAMPLE = [
    {
        "slug": "first",
        "title": "Първа",
        "slides": [
            {"chapter": "Глава A", "title": "Едно", "html": "<p>a</p>"},
            {"chapter": "Глава A", "title": "Две", "html": "<p>b</p>"},
            {"chapter": "Глава B", "title": "Три", "html": "<p>c</p>"},
        ],
    },
    {
        "slug": "second",
        "title": "Втора",
        "slides": [{"chapter": "Глава A", "title": "Едно", "html": "<p>d</p>"}],
    },
]


def test_replace_all_saves_every_presentation(app):
    with app.app_context():
        presentations.replace_all(SAMPLE)
        saved = presentations.get_all()
    assert [row["slug"] for row in saved] == ["first", "second"]
    assert saved[0]["title"] == "Първа"


def test_replace_all_replaces_the_old_data(app):
    with app.app_context():
        presentations.replace_all(SAMPLE)
        presentations.replace_all(SAMPLE[:1])
        saved = presentations.get_all()
    assert len(saved) == 1


def test_get_by_slug(app):
    with app.app_context():
        presentations.replace_all(SAMPLE)
        found = presentations.get_by_slug("second")
        assert found["title"] == "Втора"
        assert presentations.get_by_slug("nope") is None


def test_get_first(app):
    with app.app_context():
        presentations.replace_all(SAMPLE)
        assert presentations.get_first()["slug"] == "first"


def test_get_by_slug_finds_the_seeded_presentation(app, client):
    """The real content folder is loaded by seed-db."""
    app.test_cli_runner().invoke(args=["seed-db"])
    with app.app_context():
        first = presentations.get_first()
        assert first is not None
        assert presentations.get_by_slug(first["slug"])["title"] == first["title"]


def test_content_files_have_slides():
    for presentation in content.read_all():
        assert presentation["slides"], presentation["slug"]
