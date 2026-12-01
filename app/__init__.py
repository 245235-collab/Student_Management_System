"""Application package factory for the Student Management System."""

from flask import Flask

from app.routes import bp


def create_app() -> Flask:
    """Create and configure the Flask application."""
    app = Flask(__name__, template_folder="../templates")
    app.register_blueprint(bp)
    return app


app = create_app()
