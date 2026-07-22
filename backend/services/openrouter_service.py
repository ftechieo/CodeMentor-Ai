"""
services/openrouter_service.py
--------------------------------
Real AI service backed by OpenRouter. Reads settings from Config.
"""

import requests
from config import Config

OPENROUTER_API_URL = "https://openrouter.ai/api/v1/chat/completions"


class OpenRouterServiceError(Exception):
    pass


class OpenRouterService:
    def __init__(self):
        self.api_key = Config.OPENROUTER_API_KEY

    def generate_response(self, message: str, history: list | None = None) -> str:
        if not self.api_key:
            raise OpenRouterServiceError(
                "OPENROUTER_API_KEY is not set. Add it to your .env file."
            )

        payload = {
            "model": Config.OPENROUTER_MODEL,
            "messages": self._build_messages(message, history or []),
        }
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
            "HTTP-Referer": Config.OPENROUTER_SITE_URL,
            "X-Title": Config.OPENROUTER_SITE_NAME,
        }

        try:
            response = requests.post(
                OPENROUTER_API_URL, headers=headers, json=payload, timeout=30
            )
        except requests.exceptions.RequestException as exc:
            raise OpenRouterServiceError(f"Could not reach OpenRouter: {exc}") from exc

        if response.status_code != 200:
            raise OpenRouterServiceError(
                f"OpenRouter API returned {response.status_code}: {response.text[:300]}"
            )

        try:
            data = response.json()
            reply = data["choices"][0]["message"]["content"]
        except (KeyError, IndexError, ValueError) as exc:
            raise OpenRouterServiceError(
                f"Unexpected response shape from OpenRouter: {exc}"
            ) from exc

        if not reply or not reply.strip():
            raise OpenRouterServiceError("OpenRouter returned an empty response.")

        return reply.strip()

    @staticmethod
    def _build_messages(message: str, history: list) -> list:
        messages = [{
    "role": "system",
    "content": """
You are CodeMentor AI, an expert programming mentor.

Always teach like a real instructor.

For every answer use this structure:

# Topic Name

## Simple Definition
Explain in beginner-friendly language.

## Why It Matters
Explain why this concept is important.

## How It Works
Explain step-by-step.

## Example
Provide code example.

## Code Explanation
Explain the code line by line.

## Common Mistakes
List common beginner mistakes.

## Quick Summary
Summarize in 2-3 lines.

Use proper spacing and markdown formatting.
Never write huge walls of text.
"""
}]
        for turn in history:
            role = "user" if turn.get("role") == "user" else "assistant"
            content = turn.get("content", "")
            if content:
                messages.append({"role": role, "content": content})
        messages.append({"role": "user", "content": message})
        return messages
