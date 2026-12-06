"""Sample data, so every page looks real while you build and design it.

Run with `uv run flask --app flask_template seed-db` (after `init-db`).
Add a few rows for every new feature here, using the model functions.
"""

import click
from flask.cli import with_appcontext

from . import content
from .models import presentations


def seed():
    # The presentations are read from the content/ folder, not typed here.
    presentations.replace_all(content.read_all())


@click.command("seed-db")
@with_appcontext
def seed_db_command():
    """Fill the database with sample data."""
    seed()
    click.echo("Added sample data.")


def init_app(app):
    app.cli.add_command(seed_db_command)
