from flask_template.freeze import freeze


def test_freeze_saves_every_page(tmp_path):
    target = tmp_path / "build"
    count = freeze(target, "https://example.org")
    assert count > 3
    assert (target / "index.html").is_file()
    assert (target / "search-index.json").is_file()
    assert (target / "static" / "css" / "style.css").is_file()
    assert (target / "presentation" / "01-sreda-git-i-proekt" / "index.html").is_file()
    assert (target / "presentation" / "01-sreda-git-i-proekt" / "a3.html").is_file()
    assert (target / "read" / "01-sreda-git-i-proekt.html").is_file()
    assert "/presentation/:slug/:slide" in (target / "_redirects").read_text()


def test_freeze_puts_the_site_address_in_the_qr_code(tmp_path):
    freeze(tmp_path / "build", "https://example.org")
    html = (tmp_path / "build" / "index.html").read_text()
    assert 'class="qr-url">https://example.org/<' in html


def test_freeze_replaces_an_old_build(tmp_path):
    target = tmp_path / "build"
    target.mkdir()
    (target / "old.html").write_text("old")
    freeze(target, "https://example.org")
    assert not (target / "old.html").exists()


def test_freeze_allows_scripts_only_from_the_site_and_jsdelivr(tmp_path):
    freeze(tmp_path / "build", "https://example.org")
    rules = (tmp_path / "build" / "_headers").read_text()
    assert (
        "Content-Security-Policy: script-src 'self' https://cdn.jsdelivr.net" in rules
    )
    assert "unsafe-inline" not in rules
