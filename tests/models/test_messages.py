from flask_template.models import messages


def test_get_all_empty_at_start(app):
    with app.app_context():
        assert list(messages.get_all()) == []


def test_create_and_get_all(app):
    with app.app_context():
        messages.create("Ada")
        messages.create("Grace")
        names = [m["name"] for m in messages.get_all()]
    assert names == ["Grace", "Ada"]
