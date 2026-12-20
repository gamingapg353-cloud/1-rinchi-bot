
from flask import Flask, request, jsonify
import requests
import os
from dotenv import load_dotenv
from flask_cors import CORS

load_dotenv()

app = Flask(__name__)
CORS(app)

# Telegram sozlamalari
BOT_TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

# Telegramga xabar yuborish
def send_telegram_message(message):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

    data = {
        "chat_id": CHAT_ID,
        "text": message
    }

    response = requests.post(url, json=data, timeout=10)
    return response.json()


# API endpoint
@app.route("/api/send-message", methods=["POST"])
def send_message():
    data = request.get_json(silent=True) or {}

    email = data.get("email", "").strip()
    message = data.get("message", "").strip()

    if not email or not message:
        return jsonify({
            "error": "Email va xabarni kiriting"
        }), 400

    text = f"""
📩 YANGI MUROJAAT!

📧 Email: {email}

💬 Xabar: {message}
"""

    try:
        result = send_telegram_message(text)

        if not result.get("ok"):
            return jsonify({
                "error": "Telegram xatosi"
            }), 502

        return jsonify({
            "success": True,
            "message": "Xabar yuborildi"
        })

    except requests.RequestException:
        return jsonify({
            "error": "Telegram bilan aloqa yo'q"
        }), 502


# Server
if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=7777,
        debug=False
    )
