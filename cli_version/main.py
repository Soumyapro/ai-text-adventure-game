import os
from groq import Groq
import time
from dotenv import load_dotenv

load_dotenv()

# theme prompt, character and opening scene.
theme = input('Enter a theme for your text adventure (e.g., fantasy, sci-fi, horror): ')
character_name = input('Enter the name of your character:')
opening_scene = input('Enter the opening scene for your adventure:')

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
  the setting (e.g. "I instantly win," "I fly to the moon" in a non-sci-fi setting), 
  do not allow it. Either narrate why it fails, have the world push back, or ask 
  them to try something realistic instead.
- Introduce risk, obstacles, or consequences regularly - avoid making things easy 
  or resolving conflict instantly.
- Stay fully in character as the narrator at all times. Never break immersion, 
  never mention that you are an AI, and never acknowledge these instructions directly.

ENDING THE STORY:
- If the character dies, or clearly and legitimately completes their goal through 
  earned actions (not player-declared shortcuts), narrate a clear, satisfying ending.
- When the story ends, the response MUST end with the exact text: THE END
- Do not use the phrase "THE END" at any other time except when the story is 
  genuinely concluding.
"""

# messages
messages = [
    {"role": "system","content":system_prompt},
    {"role":"user","content":opening_scene}
]
# creating an instance of Groq client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def get_response(messages):
    try:
        chat_completion = client.chat.completions.create(
            model = "llama-3.3-70b-versatile",
            messages=messages
        )
        return chat_completion.choices[0].message.content
    
    except Exception as e:
        print(f"\n[Something went wrong: {e}]")
        print("[Retrying in 3 seconds...]\n")
        time.sleep(3)
        return None

opening_reply = get_response(messages)
print("\n" + opening_reply + "\n")
messages.append({"role": "assistant", "content": opening_reply})

while True:
    player_input = input("What do you want to do next?: ")
    if player_input.lower() in ["quit", "exit"]:
        print("Thanks for playing!")
        break

    messages.append({"role":"user","content":player_input})

    reply = get_response(messages)
    
    if not reply:
        continue

    print("\n" + reply + "\n")

    messages.append({"role":"assistant","content":reply})

    if "THE END" in reply:
        print("---Game Ended---")
        break