from ..db import get_db


def get_for_presentation(presentation_id, track="all"):
    """Return the slides of one presentation visible on a track, in order.

    Slides for "all" are always shown; the others only on their own track.
    """
    return (
        get_db()
        .execute(
            "SELECT * FROM slides"
            " WHERE presentation_id = ? AND track IN ('all', ?)"
            " ORDER BY position, id",
            (presentation_id, track),
        )
        .fetchall()
    )


def count_for_presentation(presentation_id):
    """Return how many slides one presentation has."""
    return (
        get_db()
        .execute(
            "SELECT COUNT(*) FROM slides WHERE presentation_id = ?",
            (presentation_id,),
        )
        .fetchone()[0]
    )


def get_by_slug(presentation_id, slug):
    """Return one slide of a presentation by its short address, or None."""
    return (
        get_db()
        .execute(
            "SELECT * FROM slides WHERE presentation_id = ? AND slug = ?",
            (presentation_id, slug),
        )
        .fetchone()
    )


def get_all_for_presentation(presentation_id):
    """Return every slide of one presentation, of all tracks, in order."""
    return (
        get_db()
        .execute(
            "SELECT * FROM slides WHERE presentation_id = ? ORDER BY position, id",
            (presentation_id,),
        )
        .fetchall()
    )


def get_all_on_track(track="all"):
    """Return the slides of every presentation visible on a track, in order.

    Each row also carries its presentation's slug and title, for search results.
    """
    return (
        get_db()
        .execute(
            "SELECT slides.*,"
            " presentations.slug AS presentation_slug,"
            " presentations.title AS presentation_title"
            " FROM slides"
            " JOIN presentations ON presentations.id = slides.presentation_id"
            " WHERE slides.track IN ('all', ?)"
            " ORDER BY presentations.position, presentations.id,"
            " slides.position, slides.id",
            (track,),
        )
        .fetchall()
    )


def get_all_slides():
    """Return the slides of every presentation, of all tracks, in order.

    Each row also carries its presentation's slug and title, for search.
    """
    return (
        get_db()
        .execute(
            "SELECT slides.*,"
            " presentations.slug AS presentation_slug,"
            " presentations.title AS presentation_title"
            " FROM slides"
            " JOIN presentations ON presentations.id = slides.presentation_id"
            " ORDER BY presentations.position, presentations.id,"
            " slides.position, slides.id"
        )
        .fetchall()
    )
