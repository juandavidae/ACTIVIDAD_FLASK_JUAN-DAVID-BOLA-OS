import os
from dotenv import load_dotenv
from urllib.parse import quote_plus

load_dotenv()


class Config:
    DB_USER = os.getenv("DB_USER", "postgres")
    DB_PASSWORD = os.getenv("DB_PASSWORD", "Estu26!")
    DB_HOST = os.getenv("DB_HOST", "localhost")
    DB_PORT = os.getenv("DB_PORT", "5432")
    DB_NAME = os.getenv("DB_NAME", "tienda_online_1")  # <- Corregido sin el _1

    # Codificamos las credenciales para evitar problemas con el signo "!"
    USER_SAFE = quote_plus(DB_USER)
    PASS_SAFE = quote_plus(DB_PASSWORD)

    # Armamos la URI de forma segura
    SQLALCHEMY_DATABASE_URI = (
        f"postgresql://{USER_SAFE}:{PASS_SAFE}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SECRET_KEY = os.getenv("SECRET_KEY", "tienda_online_secret_key")