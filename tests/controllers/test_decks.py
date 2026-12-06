def test_index_shows_the_presentations(app, client):
    app.test_cli_runner().invoke(args=["seed-db"])
    response = client.get("/")
    assert response.status_code == 200
    assert "Избери презентация".encode() in response.data
    assert "Част 1: локалната среда".encode() in response.data


def test_index_works_without_data(client):
    response = client.get("/")
    assert response.status_code == 200
    assert "Избери презентация".encode() in response.data


def test_show_a_presentation(app, client):
    app.test_cli_runner().invoke(args=["seed-db"])
    response = client.get("/presentation/01-sreda-git-i-proekt")
    assert response.status_code == 200
    assert "Добре дошли".encode() in response.data
    assert b"slide-title" in response.data


def test_show_unknown_presentation_is_404(client):
    assert client.get("/presentation/nope").status_code == 404


def test_show_leaves_out_the_other_track_slides(app, client):
    """Node.js slides are not on the page before a track is chosen."""
    app.test_cli_runner().invoke(args=["seed-db"])
    response = client.get("/presentation/01-sreda-git-i-proekt")
    assert response.status_code == 200
    assert "Node.js: инсталиране".encode() not in response.data
    assert "Добре дошли".encode() in response.data


def test_show_a_track_in_the_address(app, client):
    """?track=python shows the Python slides and still hides the Node.js ones."""
    app.test_cli_runner().invoke(args=["seed-db"])
    response = client.get("/presentation/01-sreda-git-i-proekt?track=python")
    assert "Python: инсталиране на uv".encode() in response.data
    assert "Node.js: инсталиране".encode() not in response.data


def test_show_an_unknown_track_shows_only_the_common_slides(app, client):
    app.test_cli_runner().invoke(args=["seed-db"])
    response = client.get("/presentation/01-sreda-git-i-proekt?track=java")
    assert "Python: инсталиране на uv".encode() not in response.data
    assert "Добре дошли".encode() in response.data
