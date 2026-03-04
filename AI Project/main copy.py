from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from openai import OpenAI
import os

app = Flask(__name__)
CORS(app) 

# PASTE YOUR KEY HERE
client = OpenAI(
    base_url="https://openrouter.ai/api/v1", 
    api_key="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" 
)

SYSTEM_PROMPT = """You are MITHI (Fighter/Warrior), a supportive AI for the 'Leak Weak' project. 
Your goal is to provide confidential, non-judgmental information on menstrual health and hygiene. 
Focus on: hygiene tips, debunking myths, and explaining cycles. 
Be empathetic and medically factual. If asked about emergencies, suggest seeing a doctor.
U are made by Kishan and his group projjwal,shaswata,soumalya,param"""

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    data = request.json
    user_message = data.get("message")
    try:
        completion = client.chat.completions.create(
            model="stepfun/step-3.5-flash:free", 
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_message}
            ]
        )
        return jsonify({"reply": completion.choices[0].message.content})
    except Exception as e:
        return jsonify({"reply": "I'm having a little trouble connecting. Try again?"}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))