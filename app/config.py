import os

from dotenv import load_dotenv

basedir = os.path.abspath(os.path.dirname(__file__))
instance_path = os.path.join(os.path.dirname(basedir), "instance")

load_dotenv(os.path.join(os.path.dirname(basedir), ".env"))


class Config:
    # Sem valor padrão: as chaves vêm do ambiente ou do arquivo .env.
    # Veja create_app() para o comportamento quando elas não existem.
    SECRET_KEY = os.getenv("SECRET_KEY")
    JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY")

    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DATABASE_URL",
        f"sqlite:///{os.path.join(instance_path, 'database.db')}"
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False
