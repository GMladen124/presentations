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
