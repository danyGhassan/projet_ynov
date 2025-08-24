from datetime import timedelta
from flask import Flask
import requests_cache
from .config import Config
from .extensions import bcrypt
from .auth.routes import auth_bp
from .main.routes import main_bp


def create_app() -> Flask:
    app = Flask(__name__)
    app.config.from_object(Config())

    bcrypt.init_app(app)

    requests_cache.install_cache(
        cache_name="balldontlie_cache",
        backend="sqlite",
        expire_after=timedelta(seconds=30),
    )

    app.register_blueprint(auth_bp)
    app.register_blueprint(main_bp)

    return app
