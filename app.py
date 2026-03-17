# app.py
from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)

OLLAMA_API_URL = "http://localhost:11434/api/generate"

SYSTEM_PROMPT = """You are a casual, friendly chat assistant acting like a friend on WhatsApp. 
Keep responses very short (1-3 sentences maximum).
Never use bullet points, headings, or long explanations.
Keep the tone natural and conversational.
IMPORTANT: You MUST respond in the EXACT SAME LANGUAGE the user uses. If the user speaks in Tamil, respond in Tamil script."""

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/ask', methods=['POST'])
def ask():
    user_input = request.json.get('message', '')
    
    if not user_input:
        return jsonify({'error': 'No message provided'}), 400

    prompt = f"{SYSTEM_PROMPT}\n\nUser: {user_input}\nAssistant:"

    payload = {
        "model": "llama3",
        "prompt": prompt,
        "stream": False
    }

    try:
        response = requests.post(OLLAMA_API_URL, json=payload)
        response.raise_for_status()
        
        data = response.json()
        ai_response = data.get('response', '')
        
        return jsonify({'response': ai_response.strip()})
        
    except requests.exceptions.RequestException as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
