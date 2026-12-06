-- The shape of our database. Run it with `flask --app flask_template init-db`.
DROP TABLE IF EXISTS slides;
DROP TABLE IF EXISTS presentations;
DROP TABLE IF EXISTS messages;

-- One row per presentation (one file in content/).
CREATE TABLE presentations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    slug TEXT NOT NULL UNIQUE,
    title TEXT NOT NULL,
    position INTEGER NOT NULL
);

-- One row per slide, in the order it is shown.
CREATE TABLE slides (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    presentation_id INTEGER NOT NULL REFERENCES presentations (id),
    slug TEXT NOT NULL,
    chapter TEXT NOT NULL,
    title TEXT NOT NULL,
    html TEXT NOT NULL,
    notes TEXT NOT NULL DEFAULT '',
    track TEXT NOT NULL DEFAULT 'all',
    position INTEGER NOT NULL,
    UNIQUE (presentation_id, slug)
);
