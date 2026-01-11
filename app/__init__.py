"""Flask E-Commerce Application."""

from flask import Flask

def create_app():
    """Create and configure the Flask application."""
    app = Flask(__name__)
    app.config["SECRET_KEY"] = "dev-secret-key"
    
    # Register blueprints here
    
    return app
