"""
routes/chat.py
---------------
HTTP layer for chat: request validation, status codes, response shape.
Uses OpenRouterService for the actual AI call.
"""

from flask import Blueprint, request, jsonify
from services.openrouter_service import OpenRouterService, OpenRouterServiceError

chat_bp = Blueprint("chat", __name__)

ai_service = OpenRouterService()


@chat_bp.route("", methods=["POST"])
def send_message():
    data = request.get_json(silent=True)

    if not data or "message" not in data:
        return jsonify({
            "error": "Bad Request",
            "message": "Request body must be JSON with a 'message' field."
        }), 400

    user_message = str(data["message"]).strip()
    if not user_message:
        return jsonify({
            "error": "Bad Request",
            "message": "'message' cannot be empty."
        }), 400

    history = data.get("history", [])
    if not isinstance(history, list):
        return jsonify({
            "error": "Bad Request",
            "message": "'history' must be a list of {role, content} objects."
        }), 400

    try:
        reply = ai_service.generate_response(user_message, history)
        return jsonify({"reply": reply}), 200

    except OpenRouterServiceError as exc:
        return jsonify({"error": "AI Service Error", "message": str(exc)}), 502

    except Exception:
        return jsonify({
            "error": "Internal Server Error",
            "message": "Something went wrong while processing your message."
        }), 500
