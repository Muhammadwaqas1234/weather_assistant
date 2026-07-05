const input = document.getElementById("userInput");
const msgBox = document.getElementById("messages");
const sendBtn = document.getElementById("sendBtn");

sendBtn.addEventListener("click", sendMessage);
input.addEventListener("keypress", (e) => {
    if (e.key === "Enter") sendMessage();
});

function useExample(chip) {
    input.value = chip.innerText;
    input.focus();
}

/* ---------- status ---------- */

async function checkHealth() {
    const pill = document.getElementById("statusPill");
    const text = document.getElementById("statusText");
    try {
        const res = await fetch("/health");
        const data = await res.json();
        if (data.agent_ready) {
            pill.className = "pill online";
            text.textContent = `Agent ready · ${data.model}`;
        } else {
            pill.className = "pill offline";
            text.textContent = "Agent offline";
        }
    } catch {
        pill.className = "pill offline";
        text.textContent = "API unreachable";
    }
}

/* ---------- messages ---------- */

function removeWelcome() {
    const w = document.getElementById("welcome");
    if (w) w.remove();
}

function addMessage(text, type) {
    const msg = document.createElement("div");
    msg.className = `msg ${type}`;
    msg.innerText = text;
    msgBox.appendChild(msg);
    msgBox.scrollTop = msgBox.scrollHeight;
    return msg;
}

async function sendMessage() {
    const message = input.value.trim();
    if (!message || sendBtn.disabled) return;

    removeWelcome();
    addMessage(message, "user");
    input.value = "";
    sendBtn.disabled = true;

    const typingElem = document.createElement("div");
    typingElem.className = "msg bot";
    typingElem.innerHTML = '<div class="typing"><span></span><span></span><span></span></div>';
    msgBox.appendChild(typingElem);
    msgBox.scrollTop = msgBox.scrollHeight;

    try {
        const formData = new FormData();
        formData.append("message", message);
        const res = await fetch("/ask", { method: "POST", body: formData });
        const data = await res.json();

        typingElem.remove();
        if (res.ok) {
            addMessage(data.response, "bot");
        } else {
            addMessage(data.detail || `Request failed (${res.status})`, "bot error");
        }
    } catch {
        typingElem.remove();
        addMessage("Cannot reach the server. Is the backend running?", "bot error");
    } finally {
        sendBtn.disabled = false;
        input.focus();
    }
}

window.addEventListener("load", checkHealth);
