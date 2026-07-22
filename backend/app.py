"""
app.py
------
Application factory and entry point.

Change from before: this now ALSO serves the frontend (frontend/index.html)
directly, instead of you needing to run a separate frontend server. That
means the page and the API are on the same origin (http://127.0.0.1:5000),
so there is no CORS problem to fight -- the browser never blocks the
fetch("/api/chat") call because it's not a cross-origin request anymore.
"""

import os
from flask import Flask, jsonify, send_from_directory
from flask_cors import CORS

from config import Config
from routes.chat import chat_bp

# backend/app.py -> backend/ -> project root -> frontend/
BACKEND_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(BACKEND_DIR)
FRONTEND_DIR = os.path.join(PROJECT_ROOT, "frontend")


def create_app() -> Flask:
    app = Flask(__name__, static_folder=FRONTEND_DIR, static_url_path="")

    app.config.from_object(Config)
    Config.validate()

    CORS(app, origins=Config.CORS_ORIGINS, supports_credentials=True)

    app.register_blueprint(chat_bp, url_prefix="/api/chat")

    @app.route("/api/health", methods=["GET"])
    def health():
        return jsonify({"status": "ok", "service": "CodeMentor AI Backend"}), 200

    @app.route("/")
    def serve_frontend():
        return send_from_directory(FRONTEND_DIR, "index.html")

    @app.errorhandler(404)
    def not_found(_e):
        return jsonify({
            "error": "Not Found",
            "message": "The requested endpoint does not exist."
        }), 404

    @app.errorhandler(405)
    def method_not_allowed(_e):
        return jsonify({
            "error": "Method Not Allowed",
            "message": "This HTTP method is not supported on this endpoint."
        }), 405

    @app.errorhandler(500)
    def internal_error(_e):
        return jsonify({
            "error": "Internal Server Error",
            "message": "Something went wrong on our end."
        }), 500

    return app


if __name__ == "__main__":
    flask_app = create_app()
    flask_app.run(host=Config.HOST, port=Config.PORT, debug=Config.DEBUG)
