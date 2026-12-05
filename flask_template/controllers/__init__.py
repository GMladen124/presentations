from . import hello


def register_controllers(app):
    """Register every controller (blueprint) here. One line per controller."""
    app.register_blueprint(hello.bp)
    app.add_url_rule("/", endpoint="index")
