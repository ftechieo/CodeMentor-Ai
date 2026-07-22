"""
config.py
---------
Central settings. Added OPENROUTER_API_KEY / OPENROUTER_MODEL here (and a
startup check for the key) so it's no longer read ad-hoc inside
openrouter_service.py -- one consistent place for every setting, and the
app now refuses to start with a clear error if the key is missing instead
of failing on the first chat request.
"""

import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    # --- Server ---
    FLASK_ENV = os.getenv("FLASK_ENV", "development")
    DEBUG = FLASK_ENV == "development"
    HOST = os.getenv("HOST", "0.0.0.0")
    PORT = int(os.getenv("PORT", 5000))

    # --- CORS (kept even though the frontend is now served by this same
    # Flask app, in case you open the frontend from a different origin
    # during development, e.g. a live-reload server) ---
    CORS_ORIGINS = [
        origin.strip()
        for origin in os.getenv("CORS_ORIGINS", "http://localhost:3000").split(",")
        if origin.strip()
    ]

    # --- OpenRouter ---
    OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
    OPENROUTER_MODEL = os.getenv("OPENROUTER_MODEL", "openai/gpt-4o-mini")
    OPENROUTER_SITE_URL = os.getenv("OPENROUTER_SITE_URL", "http://localhost:5000")
    OPENROUTER_SITE_NAME = os.getenv("OPENROUTER_SITE_NAME", "CodeMentor AI")

    @staticmethod
    def validate():
        missing = []
        if not Config.OPENROUTER_API_KEY:
            missing.append("OPENROUTER_API_KEY")
        if missing:
            raise EnvironmentError(
                "Missing required environment variable(s): "
                + ", ".join(missing)
                + ". Copy .env.example to .env and fill in the values."
            )
