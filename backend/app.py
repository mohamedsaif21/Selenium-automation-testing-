from flask import Flask, request, jsonify
from flask_cors import CORS
from groq import Groq
import os

app = Flask(__name__)
CORS(app)

# Use environment variable for API key
client = Groq(
    api_key=os.getenv("GROQ_API_KEY", "your_api_key_here")
)

@app.route("/chat", methods=["POST"])
def chat():

    data = request.json
    user_message = data.get("message")

    try:

        completion = client.chat.completions.create(

            model="llama-3.3-70b-versatile",

            messages=[
                {
                    "role": "system",
                    "content": "You are a helpful AI assistant."
                },

                {
                    "role": "user",
                    "content": user_message
                }
            ]
        )

        reply = completion.choices[0].message.content

        return jsonify({
            "reply": reply
        })

    except Exception as e:

        print(e)

        return jsonify({
            "reply": str(e)
        })

if __name__ == "__main__":
    app.run(debug=True)