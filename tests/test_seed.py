from flask_template.models import messages


def test_seed_db_adds_sample_data(app):
    result = app.test_cli_runner().invoke(args=["seed-db"])
    assert "Added sample data" in result.output
    with app.app_context():
        assert len(messages.get_all()) >= 1
