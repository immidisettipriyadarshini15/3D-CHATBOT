from flask import Flask, render_template, request, jsonify
import requests
import json
from datetime import datetime   # ✅ import datetime

app = Flask(__name__)

# Your API key
OPENROUTER_API_KEY = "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"
OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"

# Load fallback data
with open("data.json", "r") as f:
    fallback_data = json.load(f)

def get_response(user_input):
    user_input_lower = user_input.lower()

    # ✅ Handle date/time locally
    if "date" in user_input_lower:
        return "📅 Today's date is " + datetime.now().strftime("%A, %d %B %Y")
    if "time" in user_input_lower:
        return "⏰ Current time is " + datetime.now().strftime("%I:%M %p")

    # Otherwise call API
    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": "openai/gpt-4o-mini",
        "messages": [
            {"role": "system", "content": "You are a futuristic 3D chatbot with animations."},
            {"role": "user", "content": user_input}
        ]
    }

    try:
        response = requests.post(OPENROUTER_URL, headers=headers, json=data)
        if response.status_code == 200:
            return response.json()["choices"][0]["message"]["content"]
        else:
            return fallback_data.get(user_input_lower, "⚠️ I couldn’t connect to AI, try again.")
    except:
        return fallback_data.get(user_input_lower, "⚠️ Offline mode: I can only give basic replies.")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message")
    bot_response = get_response(user_message)
    return jsonify({"response": bot_response})

if __name__ == "__main__":
    app.run(debug=True)
