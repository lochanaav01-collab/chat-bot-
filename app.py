from flask import Flask, render_template, request, jsonify
from ai_engine import chatbot_response
import uuid

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("chat.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    user_message = data["message"]
    session_id = data.get("session_id")

    if not session_id:
        session_id = str(uuid.uuid4())

    reply = chatbot_response(user_message, session_id)

    return jsonify({
        "reply": reply,
        "session_id": session_id
    })

if __name__ == "__main__":
    app.run(debug=True)
