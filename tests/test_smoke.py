def test_every_page_loads(app, client):
    """Open every plain GET page; none may crash (status 500)."""
    for rule in app.url_map.iter_rules():
        if "GET" in rule.methods and not rule.arguments and rule.endpoint != "static":
            response = client.get(rule.rule)
            assert response.status_code < 500, rule.rule
