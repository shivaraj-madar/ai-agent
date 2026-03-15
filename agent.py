from flask import Flask, request, jsonify

app = Flask(__name__)

def ai_agent(user_input):
    if "hello" in user_input.lower():
        return "Hello! How can I assist you?"
    elif "price" in user_input.lower():
        return "Please check the product catalog for prices."
    elif "help" in user_input.lower():
        return "Sure! I am here to help you."
    else:
        return "I will forward your request to the support team."

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_message = data.get("message", "")
    response = ai_agent(user_message)
    return jsonify({"response": response})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)