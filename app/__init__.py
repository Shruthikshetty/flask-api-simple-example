from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_restful import Api
from config import DevelopmentConfig
import os

# Initialize extensions
db = SQLAlchemy()
api = Api()

def create_app(config_class=DevelopmentConfig):
    """Application factory pattern"""
    #The instance_relative_config=True parameter tells your Flask application to look for configuration files relative to a special directory called the instance folder.
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(config_class)

    # Ensure the instance folder exists
    try:
        os.makedirs(app.instance_path)
    except OSError:
        pass

    # Initialize extensions with the app
    db.init_app(app)
    api = Api(app)

    with app.app_context():
        # Import resources after initializing extensions
        from .resources.user import Users, User

        # Create database tables if they don't exist
        db.create_all()

        # Add resources to the API
        api.add_resource(Users, "/users")
        api.add_resource(User, "/users/<int:id>")

        @app.route("/")
        def home():
            return "Flask REST API"

    return app
