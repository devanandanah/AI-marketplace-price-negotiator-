const session_id = Math.random().toString(36).substring(7);

async function sendMessage() {
    let msg = document.getElementById("message").value;
    let product = document.getElementById("product").value;
    let chatbox = document.getElementById("chatbox");

    if (!msg.trim()) return;

    chatbox.innerHTML += `
    <div class="msg-row user-row">
        <div class="msg user">${msg}</div>
    </div>`;

    document.getElementById("message").value = "";

    let typing = document.createElement("div");
    typing.className = "msg-row bot-row";
    typing.innerHTML = `<div class="msg bot">Typing...</div>`;
    chatbox.appendChild(typing);

    chatbox.scrollTop = chatbox.scrollHeight;

    let res = await fetch("http://127.0.0.1:8000/chat", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({message: msg, product: product, session_id: session_id})
    });

    let data = await res.json();
    typing.remove();

    chatbox.innerHTML += `
    <div class="msg-row bot-row">
        <div class="msg bot">${data.response}</div>
    </div>`;

    chatbox.scrollTop = chatbox.scrollHeight;
}