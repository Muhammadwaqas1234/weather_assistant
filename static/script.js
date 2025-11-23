const input = document.getElementById("userInput");
const msgBox = document.getElementById("messages");
const sendBtn = document.getElementById("sendBtn");

sendBtn.addEventListener("click", sendMessage);
input.addEventListener("keypress", function(e) {
    if (e.key === "Enter") sendMessage();
});

async function sendMessage() {
    const message = input.value.trim();
    if (!message) return;

    addMessage(message, "user");
    input.value = "";

    // Typing indicator
    const typingElem = document.createElement("div");
    typingElem.className = "msg bot";
    typingElem.innerHTML = `<div class="typing"><span></span><span></span><span></span></div>`;
    msgBox.appendChild(typingElem);
    msgBox.scrollTop = msgBox.scrollHeight;

    // Call backend
    const formData = new FormData();
    formData.append("message", message);
    const res = await fetch("/ask", { method: "POST", body: formData });
    const data = await res.json();

    msgBox.removeChild(typingElem);

    addMessage(data.response, "bot");
}

function addMessage(text, type) {
    const msg = document.createElement("div");
    msg.className = `msg ${type}`;
    msg.innerHTML = text;
    msgBox.appendChild(msg);
    msgBox.scrollTop = msgBox.scrollHeight;
}
