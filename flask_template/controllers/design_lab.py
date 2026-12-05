import re
from pathlib import Path

from flask import Blueprint, abort, current_app, render_template

bp = Blueprint("design_lab", __name__, url_prefix="/design-lab")

VARIANTS = ("a", "b", "c")
TOPIC_NAME = re.compile(r"^[a-z0-9-]+$")


def _lab_folder():
    return Path(current_app.root_path) / "templates" / "design_lab"


def _topics():
    """Every design being compared is a folder in templates/design_lab/."""
    folder = _lab_folder()
    if not folder.is_dir():
        return []
    return sorted(
        p.name for p in folder.iterdir() if p.is_dir() and TOPIC_NAME.match(p.name)
    )


def _variants(topic):
    return [v for v in VARIANTS if (_lab_folder() / topic / f"{v}.html").is_file()]


@bp.before_request
def only_while_developing():
    """The design lab is a tool for the team, never part of the real site."""
    if not (current_app.debug or current_app.testing):
        abort(404)


@bp.route("/")
def index():
    """List every page or section that has design options to compare."""
    return render_template("design_lab/index.html", topics=_topics())


@bp.route("/<topic>/")
def compare(topic):
    """Show the design options for one page or section next to each other."""
    if topic not in _topics():
        abort(404)
    return render_template(
        "design_lab/compare.html", topic=topic, variants=_variants(topic)
    )


@bp.route("/<topic>/<variant>")
def show(topic, variant):
    """Show one design option as a full page."""
    if topic not in _topics() or variant not in _variants(topic):
        abort(404)
    return render_template(f"design_lab/{topic}/{variant}.html")
