const API_URL = "https://text-adventure-backend-fzcm.onrender.com";
let sessionId = null;

async function startGame() {
    const theme = document.getElementById("theme").value;
    const character_name = document.getElementById("character_name").value;
    const opening_scene = document.getElementById("opening_scene").value;

    if (!theme || !character_name || !opening_scene) return;

    const startBtn = document.querySelector("#setup .seal-btn");
    startBtn.disabled = true;
    startBtn.querySelector("span").textContent = "Weaving your tale…";

    const response = await fetch(`${API_URL}/start`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ theme, character_name, opening_scene })
    });

    const data = await response.json();
    sessionId = data.session_id;

    document.getElementById("story").textContent = data.reply;
    document.getElementById("setup").style.display = "none";
    document.getElementById("play").classList.add("active");
    document.getElementById("player_input").focus();
}

async function sendAction() {
    const input = document.getElementById("player_input");
    const player_input = input.value.trim();
    if (!player_input) return;

    const sendBtn = document.getElementById("sendBtn");
    input.disabled = true;
    sendBtn.disabled = true;
    sendBtn.querySelector("span").textContent = "…";

    const response = await fetch(`${API_URL}/action`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ session_id: sessionId, player_input })
    });

    const data = await response.json();
    const story = document.getElementById("story");
    story.textContent += "\n\n> " + player_input + "\n\n" + data.reply;

    input.value = "";
    input.disabled = false;
    sendBtn.disabled = false;
    sendBtn.querySelector("span").textContent = "Send";

    if (data.reply.includes("THE END")) {
        document.getElementById("play").classList.remove("active");
        document.getElementById("gameOver").classList.add("active");
    } else {
        input.focus();
    }
}
