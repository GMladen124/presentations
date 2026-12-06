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
