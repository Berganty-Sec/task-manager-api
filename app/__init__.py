import secrets
import warnings

from flask import Flask, jsonify
from .config import Config
from .extensions import db, jwt
from flask_cors import CORS
from flask import send_from_directory


REQUIRED_SECRETS = ("SECRET_KEY", "JWT_SECRET_KEY")


def create_app(dev=False):
    app = Flask(__name__)
    app.config.from_object(Config)

    missing = [name for name in REQUIRED_SECRETS if not app.config.get(name)]
    if missing:
        if not dev:
            raise RuntimeError(
                "Variáveis obrigatórias ausentes: " + ", ".join(missing)
                + ". Defina-as no ambiente ou no arquivo .env (veja .env.example)."
            )
        # Em desenvolvimento, gera chaves temporárias em vez de usar um valor fixo.
        # Os tokens deixam de valer quando o servidor reinicia.
        for name in missing:
            app.config[name] = secrets.token_hex(32)
        warnings.warn(
            "Chaves temporárias geradas para: " + ", ".join(missing)
            + ". Configure o .env para manter os logins entre reinícios."
        )

    CORS(app)

    db.init_app(app)
    jwt.init_app(app)

    from .routes.auth import auth_bp
    app.register_blueprint(auth_bp)
    from .routes.tasks import tasks_bp
    app.register_blueprint(tasks_bp)
    from .models import User  # Registra os models no SQLAlchemy

    @app.get("/health")
    def health():
        return jsonify({"status": "ok"})

    @app.get("/")
    def home():
        return send_from_directory("static", "ui.html")

    return app
