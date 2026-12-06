from flask_template import content
from flask_template.models import presentations


def test_seed_db_adds_sample_data(app):
    result = app.test_cli_runner().invoke(args=["seed-db"])
    assert "Added sample data" in result.output


def test_seed_db_loads_the_presentations(app):
    app.test_cli_runner().invoke(args=["seed-db"])
    with app.app_context():
        saved = presentations.get_all()
    assert len(saved) == len(content.read_all())
    assert saved[0]["title"]
