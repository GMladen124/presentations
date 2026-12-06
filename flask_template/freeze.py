"""Save the whole site as plain files, ready for a static host such as Netlify.

Run with `uv run flask --app flask_template freeze`. It loads the slides from
content/ into a fresh temporary database, opens every page with the test
client and writes it to build/. The path, the last slide and the search then
run in the browser (js/deck.js, js/read.js, js/search.js).
"""

import os
import shutil
import tempfile
from pathlib import Path

import click

SITE_URL = "https://h9300.netlify.app"
BUILD_FOLDER = "build"


def pages(app):
    """Return (address, file) for every page of the site."""
    from .models import presentations, slides

    found = [("/", "index.html"), ("/search-index.json", "search-index.json")]
    with app.app_context():
        for presentation in presentations.get_all():
            slug = presentation["slug"]
            found.append((f"/presentation/{slug}", f"presentation/{slug}/index.html"))
            found.append((f"/read/{slug}", f"read/{slug}.html"))
            for slide in slides.get_all_for_presentation(presentation["id"]):
                address = f"/presentation/{slug}/{slide['slug']}"
                found.append((address, f"presentation/{slug}/{slide['slug']}.html"))
    return found


def redirects():
    """Netlify rules: each slide's own link opens its saved page."""
    return (
        "/presentation/:slug  /presentation/:slug/index.html  200\n"
        "/presentation/:slug/:slide  /presentation/:slug/:slide.html  200\n"
        "/read/:slug  /read/:slug.html  200\n"
    )


# Scripts may come only from the site itself and from jsDelivr (GSAP).
# This also keeps out the "Powered by Netlify" badge, which Netlify adds as an
# inline script on the free plan and which cannot be turned off there.
CONTENT_SECURITY_POLICY = (
    "script-src 'self' https://cdn.jsdelivr.net; object-src 'none'; base-uri 'self'"
)


def headers():
    """Netlify rules: extra headers sent with every page."""
    return f"/*\n  Content-Security-Policy: {CONTENT_SECURITY_POLICY}\n"


def freeze(target, site_url=SITE_URL):
    """Write every page and the static files into the `target` folder."""
    from . import create_app
    from .db import init_db
    from .seed import seed

    db_fd, db_path = tempfile.mkstemp()
    try:
        app = create_app({"DATABASE": db_path})
        with app.app_context():
            init_db()
            seed()

        target = Path(target)
        if target.exists():
            shutil.rmtree(target)
        shutil.copytree(Path(app.root_path) / "static", target / "static")

        client = app.test_client()
        for address, file in pages(app):
            response = client.get(address, base_url=site_url)
            if response.status_code != 200:
                raise click.ClickException(f"{address} answered {response.status_code}")
            path = target / file
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(response.data)

        (target / "_redirects").write_text(redirects())
        (target / "_headers").write_text(headers())
        return len(pages(app))
    finally:
        os.close(db_fd)
        os.unlink(db_path)


@click.command("freeze")
@click.option("--target", default=BUILD_FOLDER, help="Folder to write the site to.")
@click.option("--site-url", default=SITE_URL, help="Address the site is served at.")
def freeze_command(target, site_url):
    """Save the whole site as plain files (for Netlify)."""
    count = freeze(target, site_url)
    click.echo(f"Saved {count} pages to {target}/.")


def init_app(app):
    app.cli.add_command(freeze_command)
