from flask import Blueprint, flash, redirect, render_template, request, url_for

from ..models import messages

bp = Blueprint("hello", __name__)


@bp.route("/")
def index():
    """The home page: show everybody we have said hello to."""
    return render_template("hello/index.html", messages=messages.get_all())


@bp.route("/add", methods=["POST"])
def add():
    """Save a new name from the form, then go back to the home page."""
    name = request.form["name"].strip()
    if name:
        messages.create(name)
    else:
        flash("Please type a name.")
    return redirect(url_for("hello.index"))
