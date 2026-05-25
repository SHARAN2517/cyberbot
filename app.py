import os

from flask import Flask, jsonify, render_template, request

from model import CyberSafetyChatbot


app = Flask(__name__)
chatbot = CyberSafetyChatbot("intents.json")


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    message = (data.get("message") or "").strip()
    context = data.get("context") or {}

    if not message:
        return jsonify(
            {
                "intent": "empty",
                "confidence": 0.0,
                "response": "Please type a cyber safety question so I can help.",
                "tips": [],
                "context": context,
            }
        ), 400

    result = chatbot.get_response(message, context=context)
    return jsonify(result)


@app.route("/health")
def health():
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)
