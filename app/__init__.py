from flask import Flask
from flask_cors import CORS
from flask_talisman import Talisman

from app.routes import register_routes


def create_app(test_config=None):
    app = Flask(__name__)
    app.config.update(TESTING=False, JSON_SORT_KEYS=False)
    if test_config:
        app.config.update(test_config)

    # HTTP is allowed for the local course lab. Enable HTTPS enforcement
    # in production after TLS termination and proxy configuration.
    Talisman(
        app,
        force_https=False,
        content_security_policy={
            "default-src": ["'self'"],
            "style-src": ["'self'", "'unsafe-inline'"],
        },
        frame_options="SAMEORIGIN",
        referrer_policy="strict-origin-when-cross-origin",
    )

    # Restrict this to the actual frontend origin in production.
    origins = app.config.get("CORS_ORIGINS", ["http://localhost:3000"])
    CORS(app, resources={r"/accounts*": {"origins": origins}})
    register_routes(app)
    return app
