from flask_template.models import presentations, slides

SAMPLE = [
    {
        "slug": "first",
        "title": "Първа",
        "slides": [
            {"chapter": "A", "title": "Всички", "html": "a", "track": "all"},
            {"chapter": "A", "title": "Python", "html": "b", "track": "python"},
            {"chapter": "A", "title": "Node", "html": "c", "track": "node"},
        ],
    }
]


def _presentation_id(app):
    with app.app_context():
        presentations.replace_all(SAMPLE)
        return presentations.get_first()["id"]


def test_all_track_shows_only_the_shared_slides(app):
    presentation_id = _presentation_id(app)
    with app.app_context():
        found = slides.get_for_presentation(presentation_id)
    assert [row["title"] for row in found] == ["Всички"]


def test_python_track_adds_the_python_slides(app):
    presentation_id = _presentation_id(app)
    with app.app_context():
        found = slides.get_for_presentation(presentation_id, "python")
    assert [row["title"] for row in found] == ["Всички", "Python"]


def test_slides_keep_their_order(app):
    presentation_id = _presentation_id(app)
    with app.app_context():
        found = slides.get_for_presentation(presentation_id, "node")
    assert [row["title"] for row in found] == ["Всички", "Node"]


def test_count_for_presentation(app):
    presentation_id = _presentation_id(app)
    with app.app_context():
        assert slides.count_for_presentation(presentation_id) == 3


def test_get_by_slug_finds_one_slide(app):
    with app.app_context():
        presentations.replace_all(
            [
                {
                    "slug": "first",
                    "title": "Първа",
                    "slides": [
                        {"slug": "a1", "chapter": "A", "title": "Едно", "html": "a"},
                        {"slug": "a2", "chapter": "A", "title": "Две", "html": "b"},
                    ],
                }
            ]
        )
        presentation_id = presentations.get_first()["id"]
        assert slides.get_by_slug(presentation_id, "a2")["title"] == "Две"
        assert slides.get_by_slug(presentation_id, "nope") is None


def test_a_slide_without_slug_gets_its_number(app):
    presentation_id = _presentation_id(app)
    with app.app_context():
        assert slides.get_by_slug(presentation_id, "1")["title"] == "Всички"


def test_all_slides_of_every_track(app):
    presentation_id = _presentation_id(app)
    with app.app_context():
        found = slides.get_all_for_presentation(presentation_id)
    assert [row["title"] for row in found] == ["Всички", "Python", "Node"]


def test_all_on_track_covers_every_presentation(app):
    with app.app_context():
        presentations.replace_all(
            SAMPLE
            + [
                {
                    "slug": "second",
                    "title": "Втора",
                    "slides": [{"chapter": "A", "title": "Още", "html": "d"}],
                }
            ]
        )
        found = slides.get_all_on_track("python")
    assert [row["title"] for row in found] == ["Всички", "Python", "Още"]
    assert found[0]["presentation_title"] == "Първа"
    assert found[2]["presentation_slug"] == "second"


def test_all_slides_covers_every_track_and_presentation(app):
    with app.app_context():
        presentations.replace_all(SAMPLE)
        found = slides.get_all_slides()
    assert [row["title"] for row in found] == ["Всички", "Python", "Node"]
    assert found[0]["presentation_slug"]


def test_all_slides_without_data_is_empty(app):
    with app.app_context():
        assert slides.get_all_slides() == []
