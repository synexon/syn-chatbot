from flask import Flask, request, jsonify
import openai

app = Flask(__name__)

@app.route('/chat', methods=['POST'])
def chat():
    user_input = request.json.get("message")
    return jsonify({"response": f"AI Response to: {user_input}"})

if __name__ == "__main__":
    app.run(debug=True)
