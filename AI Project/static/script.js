const sendBtn = document.getElementById('send-btn');
const userInput = document.getElementById('user-input');
const chatDisplay = document.getElementById('chat-display');

async function handleSend() {
    const text = userInput.value.trim();
    if (!text) return;

    addMessage(text, 'user-msg');
    userInput.value = '';

    const loadingMsg = addMessage("MITHI is thinking...", 'bot-msg');

    try {
        const response = await fetch('/chat', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ message: text })
        });
        
        const data = await response.json();
        loadingMsg.innerText = data.reply;
        
    } catch (error) {
        loadingMsg.innerText = "Connection error. Please try again.";
    }
    chatDisplay.scrollTop = chatDisplay.scrollHeight;
}

function addMessage(text, className) {
    const div = document.createElement('div');
    div.className = `msg ${className}`;
    div.innerText = text;
    chatDisplay.appendChild(div);
    chatDisplay.scrollTop = chatDisplay.scrollHeight;
    return div; 
}

sendBtn.addEventListener('click', handleSend);
userInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') handleSend();
});