const chatForm = document.querySelector("#chatForm");
const messageInput = document.querySelector("#messageInput");
const chatMessages = document.querySelector("#chatMessages");
const quickActions = document.querySelectorAll("[data-question]");
const voiceButton = document.querySelector("#voiceButton");

let chatContext = {};

function addMessage(text, sender, details = {}) {
  const message = document.createElement("article");
  message.className = `message ${sender}`;

  const bubble = document.createElement("div");
  bubble.className = "bubble";

  const paragraph = document.createElement("p");
  paragraph.textContent = text;
  bubble.appendChild(paragraph);

  if (details.tips && details.tips.length) {
    const tips = document.createElement("ul");
    tips.className = "tips";
    details.tips.forEach((tip) => {
      const item = document.createElement("li");
      item.textContent = tip;
      tips.appendChild(item);
    });
    bubble.appendChild(tips);
  }

  if (details.intent && details.intent !== "greeting") {
    const meta = document.createElement("div");
    meta.className = "meta";
    meta.textContent = `Intent: ${details.intent} | Confidence: ${details.confidence}`;
    bubble.appendChild(meta);
  }

  message.appendChild(bubble);
  chatMessages.appendChild(message);
  chatMessages.scrollTop = chatMessages.scrollHeight;
  return message;
}

function addTypingIndicator() {
  const message = document.createElement("article");
  message.className = "message bot";
  message.id = "typingIndicator";
  message.innerHTML = `
    <div class="bubble">
      <div class="typing" aria-label="Chatbot is typing">
        <span></span><span></span><span></span>
      </div>
    </div>
  `;
  chatMessages.appendChild(message);
  chatMessages.scrollTop = chatMessages.scrollHeight;
}

function removeTypingIndicator() {
  const typing = document.querySelector("#typingIndicator");
  if (typing) {
    typing.remove();
  }
}

async function sendMessage(messageText) {
  const text = messageText.trim();
  if (!text) return;

  addMessage(text, "user");
  messageInput.value = "";
  addTypingIndicator();

  try {
    const response = await fetch("/chat", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({
        message: text,
        context: chatContext
      })
    });

    const data = await response.json();
    chatContext = data.context || chatContext;

    window.setTimeout(() => {
      removeTypingIndicator();
      addMessage(data.response, "bot", data);
    }, 450);
  } catch (error) {
    removeTypingIndicator();
    addMessage("I could not reach the chatbot service. Please check that Flask is running.", "bot");
  }
}

chatForm.addEventListener("submit", (event) => {
  event.preventDefault();
  sendMessage(messageInput.value);
});

quickActions.forEach((button) => {
  button.addEventListener("click", () => {
    sendMessage(button.dataset.question);
  });
});

if ("webkitSpeechRecognition" in window || "SpeechRecognition" in window) {
  const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
  const recognition = new SpeechRecognition();
  recognition.lang = "en-US";
  recognition.interimResults = false;

  voiceButton.addEventListener("click", () => {
    recognition.start();
  });

  recognition.addEventListener("result", (event) => {
    const transcript = event.results[0][0].transcript;
    messageInput.value = transcript;
    sendMessage(transcript);
  });
} else {
  voiceButton.disabled = true;
  voiceButton.title = "Voice input is not supported in this browser";
}
