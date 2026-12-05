from ..db import get_db


def get_all():
    """Return every message, newest first."""
    return get_db().execute("SELECT * FROM messages ORDER BY id DESC").fetchall()


def create(name):
    """Save a new message."""
    db = get_db()
    db.execute("INSERT INTO messages (name) VALUES (?)", (name,))
    db.commit()
