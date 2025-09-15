from flask import Flask
from app.extensions import db, login_manager

def create_app():
    app = Flask(__name__)
    app.config.from_object('config.Config')
    print("Loaded DB URI:", app.config.get("SQLALCHEMY_DATABASE_URI"))
    db.init_app(app)
    login_manager.init_app(app)

    from app.routes import main
    app.register_blueprint(main)

    return app