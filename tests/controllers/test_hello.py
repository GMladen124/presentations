def test_index(client):
    response = client.get("/")
    assert b"Hello, World!" in response.data


def test_add(client):
    response = client.post("/add", data={"name": "Ada"})
    assert response.headers["Location"] == "/"
    assert b"Hello, Ada!" in client.get("/").data


def test_add_blank_name_is_ignored(client):
    response = client.post("/add", data={"name": "   "}, follow_redirects=True)
    assert b"Please type a name." in response.data
    assert response.data.count(b"<li>") == 0
