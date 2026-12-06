from flask import Blueprint, abort, render_template, request

from ..models import presentations, slides

bp = Blueprint("decks", __name__)


@bp.route("/")
def index():
    """The start screen: pick one of the presentations."""
    return render_template("decks/index.html", presentations=presentations.get_all())


@bp.route("/presentation/<slug>")
def show(slug):
    """The presentation as a deck: one slide at a time, with arrows."""
    presentation = presentations.get_by_slug(slug)
    if presentation is None:
        abort(404)
    track = request.args.get("track", "all")
    if track not in ("python", "node"):
        track = "all"
    return render_template(
        "decks/show.html",
        presentation=presentation,
        slides=slides.get_for_presentation(presentation["id"], track),
    )
