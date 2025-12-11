from flask import Flask
from config import Config
from project import db
from project.routes import main

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # initialize extensions
    db.init_app(app)

    # create database file + tables if not exist
    with app.app_context():
        from project.models import Student  # ensure model imported
        db.create_all()

    # register blueprints
    app.register_blueprint(main)

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)