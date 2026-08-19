# AI Text Adventure

An AI-powered text adventure game. The player chooses a theme, a character, and an opening scene, and a language model narrates the story live, remembering everything that has happened and reacting to the player's choices as the story unfolds.

**Live demo:** https://soumyapro.github.io/ai-text-adventure-game/

> Note: the backend is hosted on a free Render instance, which sleeps after periods of inactivity. If the game feels unresponsive on first load, wait 30–50 seconds for the server to wake up, then try again.

## About this project

This project has two implementations, built in sequence:

1. **`cli_version/`** : a terminal-based prototype, built first to work out the core mechanics: conversation memory, prompt design, and game logic, before adding any web layer on top.
2. **`backend/` + `docs/`** : a full web application built on that prototype: a Flask API backend and a vanilla JS frontend, with session-based conversation state supporting multiple simultaneous players. (The frontend folder is named `docs/` to satisfy GitHub Pages' publishing requirements.)

The goal was to understand how an LLM-based application is actually built end to end - not just calling an API, but structuring prompts deliberately, managing conversation state correctly across a stateless web server, and thinking through what breaks when a player tries to manipulate the story (e.g. typing "I instantly win").

## How it works

- The player provides a theme, a character name, and an opening scene.
- A system prompt establishes the model as a game master with explicit rules: stay in character, introduce risk and consequences, and - critically - treat player input as an *attempted* action rather than a guaranteed outcome, so a player can't simply declare an outcome and end the story early.
- Each turn, the full conversation history for that player's session is sent back to the model. This is what gives it the ability to "remember" earlier events - the model has no memory of its own between API calls, so the server resends the whole story so far on every turn.
- The model signals a genuine story conclusion with an exact phrase (`THE END`), which the frontend detects to end the game cleanly and offer a replay.
- Each player gets an isolated session (via a UUID), so multiple people can play independent stories against the same backend at once.

## Tech stack

- **Backend:** Python, Flask, Flask-CORS, Flask-Limiter
- **LLM:** Groq API (openai/gpt-oss-120b)
- **Frontend:** HTML, CSS, vanilla JavaScript — no frameworks
- **Deployment:** Render (backend), GitHub Pages (frontend)

## Project structure

```
ai-text-adventure-game/
├── cli_version/
│   └── main.py          # terminal prototype
├── backend/
│   ├── app.py            # Flask API (session-based, multi-player)
│   ├── requirements.txt
│   └── .gitignore
├── docs/                  # frontend, served via GitHub Pages
│   ├── index.html
│   ├── style.css
│   └── script.js
└── README.md
```

## Running it locally

**Backend:**
```bash
cd backend
pip install -r requirements.txt
```
Create a `.env` file in `backend/` with:
```
GROQ_API_KEY=your_key_here
```
Then run:
```bash
python app.py
```

**Frontend:**
Open `docs/index.html` in a browser. For local testing, set `API_URL` in `script.js` to `http://127.0.0.1:5000`.

**CLI version:**
```bash
cd cli_version
pip install groq python-dotenv
python main.py
```

## Notes

Built as a learning project to understand LLM application architecture end to end: prompt engineering, conversation state management, and the practical differences between a single-session terminal script and a deployed, multi-user web backend.
