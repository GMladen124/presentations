from flask import (
    Blueprint,
    abort,
    jsonify,
    make_response,
    render_template,
    request,
    url_for,
)

from .. import search
from ..models import presentations, slides
from ..qr import qr_svg

bp = Blueprint("decks", __name__)

TRACKS = ("python", "node")

# The student's path is remembered in the browser for a year.
TRACK_COOKIE = "track"
TRACK_COOKIE_AGE = 365 * 24 * 60 * 60

# The last slide the student saw, one cookie per presentation.
LAST_SLIDE_COOKIE = "slide_{}"


def _track():
    """Return the path picked in the link (or None) and the path to show.

    The path is picked with ?track=python or comes from the cookie;
    without either it is "all" (only the slides for everyone).
    """
    picked = request.args.get("track")
    if picked not in TRACKS:
        picked = None
    track = picked or request.cookies.get(TRACK_COOKIE)
    if track not in TRACKS:
        track = "all"
    return picked, track


def _remember_track(response, picked):
    """Save a path picked in the link in a cookie, for a year."""
    if picked:
        response.set_cookie(
            TRACK_COOKIE, picked, max_age=TRACK_COOKIE_AGE, samesite="Lax"
        )


def _search_results():
    """Return the word from ?q= and the slides on the student's path that contain it."""
    word = request.args.get("q", "").strip()
    _, track = _track()
    return word, search.find(slides.get_all_on_track(track), word)


@bp.route("/")
def index():
    """The start screen: pick a presentation, search the slides, QR code of the site.

    With ?q=word the page also lists the slides that contain the word
    (js/search.js fills the same list while typing, from /search).
    """
    site_url = url_for("decks.index", _external=True)
    word, results = _search_results()
    return render_template(
        "decks/index.html",
        presentations=presentations.get_all(),
        site_url=site_url,
        site_qr=qr_svg(site_url),
        word=word,
        results=results,
        min_length=search.MIN_LENGTH,
    )


@bp.route("/search-index.json")
def search_index():
    """Every slide's visible text as JSON; js/search.js searches it in the browser.

    The search runs in the browser, so it also works when the site is saved
    as plain files (the `freeze` command, for Netlify).
    """
    return jsonify(
        min_length=search.MIN_LENGTH,
        max_results=search.MAX_RESULTS,
        context=search.CONTEXT,
        slides=[
            {
                "presentation": slide["presentation_title"],
                "track": slide["track"],
                "title": slide["title"],
                "text": search.slide_text(slide["html"]),
                "url": url_for(
                    "decks.show",
                    slug=slide["presentation_slug"],
                    slide_slug=slide["slug"],
                ),
            }
            for slide in slides.get_all_slides()
        ],
    )


@bp.route("/presentation/<slug>")
@bp.route("/presentation/<slug>/<slide_slug>")
def show(slug, slide_slug=None):
    """The presentation as a deck: one slide at a time, with arrows.

    Every slide comes with the page; the slides of the other path are left
    out of the arrows. The path is picked with ?track=python (remembered in
    a cookie) or comes from that cookie. Without a slide in the link, the
    deck opens on the last slide the student saw (also a cookie).
    js/deck.js makes the same choices in the browser, for the saved copy
    of the site (the `freeze` command).
    """
    presentation = presentations.get_by_slug(slug)
    if presentation is None:
        abort(404)

    picked, track = _track()

    slide = None
    if slide_slug is not None:
        slide = slides.get_by_slug(presentation["id"], slide_slug)
        if slide is None:
            abort(404)
        # A link to a Python or Node.js slide opens that slide's track.
        if slide["track"] not in ("all", track):
            track = slide["track"]
    else:
        # No slide in the link: go back to the last slide the student saw,
        # if it is still there and on their path.
        last_slug = request.cookies.get(LAST_SLIDE_COOKIE.format(slug))
        if last_slug:
            last = slides.get_by_slug(presentation["id"], last_slug)
            if last is not None and last["track"] in ("all", track):
                slide = last

    all_slides = slides.get_all_for_presentation(presentation["id"])
    # The "Избери шаблон" slide: the one with the buttons that pick a path.
    choose = next((s for s in all_slides if "data-track-pick" in s["html"]), None)
    response = make_response(
        render_template(
            "decks/show.html",
            presentation=presentation,
            slides=all_slides,
            track=track,
            current_slug=slide["slug"] if slide else None,
            choose=choose,
        )
    )
    if slide is not None:
        response.set_cookie(
            LAST_SLIDE_COOKIE.format(slug),
            slide["slug"],
            max_age=TRACK_COOKIE_AGE,
            samesite="Lax",
        )
    _remember_track(response, picked)
    return response


@bp.route("/read/<slug>")
def read(slug):
    """Reading mode: the whole presentation as one long page with contents.

    Shows the slides for everyone and for the student's path, in order.
    The search field in the top bar works as on the start screen (?q=word).
    The slides of the other path come with the page too, hidden, so
    js/read.js can show them when the path changes in the browser.
    """
    presentation = presentations.get_by_slug(slug)
    if presentation is None:
        abort(404)

    picked, track = _track()
    all_slides = slides.get_all_for_presentation(presentation["id"])
    choose = next((s for s in all_slides if "data-track-pick" in s["html"]), None)
    word, results = _search_results()
    response = make_response(
        render_template(
            "decks/read.html",
            presentation=presentation,
            slides=all_slides,
            track=track,
            choose=choose,
            word=word,
            results=results,
            min_length=search.MIN_LENGTH,
        )
    )
    _remember_track(response, picked)
    return response
