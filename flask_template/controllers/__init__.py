from . import decks, design_lab


def register_controllers(app):
    """Register every controller (blueprint) here. One line per controller."""
    app.register_blueprint(decks.bp)
    app.register_blueprint(design_lab.bp)
    app.add_url_rule("/", endpoint="index")
