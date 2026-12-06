from ..db import get_db


def get_all():
    """Return every presentation, in order."""
    return (
        get_db().execute("SELECT * FROM presentations ORDER BY position, id").fetchall()
    )


def get_by_slug(slug):
    """Return one presentation by its short address, or None."""
    return (
        get_db()
        .execute("SELECT * FROM presentations WHERE slug = ?", (slug,))
        .fetchone()
    )


def get_first():
    """Return the first presentation, or None when there are none."""
    return (
        get_db()
        .execute("SELECT * FROM presentations ORDER BY position, id LIMIT 1")
        .fetchone()
    )


def replace_all(presentations):
    """Delete every presentation and its slides, then save the new ones.

    Each item is a dict with slug, title and slides (dicts with slug,
    chapter, title, html, notes, track; without a slug the slide's number
    is its address).
    """
    db = get_db()
    db.execute("DELETE FROM slides")
    db.execute("DELETE FROM presentations")
    for position, presentation in enumerate(presentations):
        cursor = db.execute(
            "INSERT INTO presentations (slug, title, position) VALUES (?, ?, ?)",
            (presentation["slug"], presentation["title"], position),
        )
        for slide_position, slide in enumerate(presentation["slides"]):
            db.execute(
                "INSERT INTO slides"
                " (presentation_id, slug, chapter, title, html, notes, track, position)"
                " VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    cursor.lastrowid,
                    slide.get("slug") or f"{slide_position + 1}",
                    slide["chapter"],
                    slide["title"],
                    slide["html"],
                    slide.get("notes", ""),
                    slide.get("track", "all"),
                    slide_position,
                ),
            )
    db.commit()
