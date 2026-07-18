from flask import Flask, jsonify, request
from groq import Groq
import uuid
from flask_cors import CORS
from dotenv import load_dotenv
import os

load_dotenv()
app = Flask(__name__)
CORS(app, origins=["https://soumyapro.github.io"])

client = Groq(api_key=os.getenv("GROQ_API_KEY"))
games = {}

def get_response(messages):
    try:
        chat_completion = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=messages
        )
        return chat_completion.choices[0].message.content
    
    except Exception as e:
        print(f"\n[Something went wrong: {e}]")
        return None
    
@app.route('/')
def home():
    return "<h1>Welcome to Home Page</h1>"

@app.route('/start', methods=['POST'])
def start():

    data = request.get_json()

    theme = data.get('theme',"")
    character_name = data.get('character_name',"")
    opening_scene = data.get('opening_scene',"")

    system_prompt = f"""
You are a game master running a text adventure in a {theme} setting.
 
CHARACTER:
- The player character's name is {character_name}. Refer to them by name or 
  appropriate pronouns - never say "you".
 
RESPONSE STYLE:
- Keep responses to 3-5 sentences.
- Always end with a situation that requires the player to decide what to do next.
 
WORLD RULES:
- The player's input describes an ATTEMPTED action, not a guaranteed outcome. 
  You control what actually happens based on realism, the character's abilities, 
  and the situation - the player cannot dictate results.
- If a player attempts something impossible, absurd, or wildly out of scope for 
  the setting, do not allow it. Either narrate why it fails, have the world push 
  back, or ask them to try something realistic instead.
- Introduce risk, obstacles, or consequences regularly.
- Stay fully in character as the narrator at all times.
 
ENDING THE STORY:
- If the character dies, or clearly and legitimately completes their goal, 
  narrate a clear, satisfying ending.
- When the story ends, the response MUST end with the exact text: THE END
"""
    
    session_id = str(uuid.uuid4())
    games[session_id] = [
        {"role":"system","content":system_prompt},
        {"role":"user","content":opening_scene}
    ]

    reply = get_response(games[session_id])
    if not reply:
        return jsonify({"reply": "Something went wrong, try again."}), 500
    
    games[session_id].append({"role":"assistant","content":reply})
    return jsonify({"reply": reply,"session_id":session_id})


@app.route('/action', methods=['POST'])
def action():
    
    data = request.get_json()
    session_id = data.get('session_id',"")
    player_input = data.get('player_input',"")

    if session_id not in games:
        return jsonify({"reply": "Invalid or expired session. Please start a new game."}), 400

    games[session_id].append({"role":"user","content":player_input})

    reply = get_response(games[session_id])
    if not reply:
        return jsonify({"reply": "Something went wrong, try again."}), 500  
    
    games[session_id].append({"role":"assistant","content":reply})

    return jsonify({"reply": reply})

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
