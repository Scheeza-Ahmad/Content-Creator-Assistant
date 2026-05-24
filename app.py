import json
import os
from typing import Any, Dict, List

import requests
from flask import Flask, jsonify, request
from dotenv import load_dotenv

ENV_PATH = os.path.join(os.path.dirname(__file__), ".env")
ENV_LOADED = load_dotenv(dotenv_path=ENV_PATH, override=True)
print(
    "[env] path=", ENV_PATH,
    "exists=", os.path.exists(ENV_PATH),
    "loaded=", ENV_LOADED,
    "has_key=", bool(os.environ.get("GROQ_API_KEY")),
    "has_model=", bool(os.environ.get("GROQ_MODEL")),
)

app = Flask(__name__, static_folder="static", static_url_path="/")

GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"
DEFAULT_MODEL = os.environ.get("GROQ_MODEL")


def build_prompt(payload: Dict[str, Any]) -> str:
    outputs = ", ".join(payload.get("outputs", [])) or "instagram caption"
    lines = [
        "You are a marketing copywriter for a clothing and jewelry business.",
        "Create content for Instagram promotion.",
        f"Outputs: {outputs}.",
        f"Tone: {payload.get('tone', 'luxury/premium')}.",
        f"Language: {payload.get('language', 'English')}.",
        f"Length: {payload.get('length', 'medium')}.",
        "Use strong value and clear benefits.",
        "Avoid emojis unless asked.",
        "Return each output with a short label.",
        "\nProduct details:",
        f"Brand: {payload.get('brand', '')}",
        f"Product name: {payload.get('product_name', '')}",
        f"Type: {payload.get('product_type', '')}",
        f"Material: {payload.get('material', '')}",
        f"Price: {payload.get('price', '')}",
        f"Audience: {payload.get('audience', '')}",
        f"Occasion: {payload.get('occasion', '')}",
        f"Style keywords: {payload.get('keywords', '')}",
        f"Unique selling point: {payload.get('usp', '')}",
        f"Call to action: {payload.get('cta', '')}",
    ]
    return "\n".join(lines)


def call_openai(messages: List[Dict[str, str]], temperature: float = 0.7) -> str:
    api_key = os.environ.get("GROQ_API_KEY")
    if not api_key:
        raise RuntimeError("Missing GROQ_API_KEY")
    if not DEFAULT_MODEL:
        raise RuntimeError("Missing GROQ_MODEL")

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }
    payload = {
        "model": DEFAULT_MODEL,
        "messages": messages,
        "temperature": temperature,
    }
    response = requests.post(GROQ_API_URL, headers=headers, data=json.dumps(payload), timeout=60)
    if response.status_code >= 400:
        raise RuntimeError(f"Groq API error: {response.status_code} {response.text}")

    data = response.json()
    return data["choices"][0]["message"]["content"].strip()


@app.route("/")
def index() -> Any:
    return app.send_static_file("index.html")


@app.route("/generate", methods=["POST"])
def generate() -> Any:
    payload = request.get_json(force=True) or {}
    prompt = build_prompt(payload)

    messages = [
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": prompt},
    ]

    try:
        content = call_openai(messages)
        return jsonify({"content": content, "prompt": prompt})
    except Exception as exc:
        return jsonify({"error": str(exc), "prompt": prompt}), 400


if __name__ == "__main__":
    app.run(debug=True, port=5001)
