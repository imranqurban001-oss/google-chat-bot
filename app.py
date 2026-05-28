from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/", methods=["GET"])
def home():
    return "Bot is running!"

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.json
    
    print("Received Data:")
    print(data)

    user_message = ""

    try:
        user_message = data["message"]["text"]
    except:
        pass

    response_text = f"You said: {user_message}"

    return jsonify({
        "text": response_text
    })

if __name__ == "__main__":
    app.run(port=5000, debug=True)