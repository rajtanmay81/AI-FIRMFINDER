const API_URL = "http://127.0.0.1:8000";

// Check session
const email = sessionStorage.getItem("email");
const userType = sessionStorage.getItem("user_type");

if (!email || !userType) {
  window.location.href = "index.html";
}

// Update header
document.getElementById("header").innerText =
  userType === "employee"
    ? "🤖 Enterprise AI Assistant (Employee)"
    : "🤖 Enterprise AI Assistant (Client)";

async function sendMessage() {
  const input = document.getElementById("question");
  const chatBox = document.getElementById("chat-box");
  const button = document.querySelector("button");

  const question = input.value.trim();
  if (!question) return;

  // Display user message
  const userDiv = document.createElement("div");
  userDiv.className = "message user";
  userDiv.innerText = question;
  chatBox.appendChild(userDiv);

  input.value = "";
  button.disabled = true;

  // Typing indicator
  const typingDiv = document.createElement("div");
  typingDiv.className = "message bot typing";
  typingDiv.innerText = "🤖 AI is typing...";
  chatBox.appendChild(typingDiv);

  chatBox.scrollTop = chatBox.scrollHeight;

  try {
    const response = await fetch(`${API_URL}/chat/`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        question: question,
        user_type: userType
      })
    });

    const data = await response.json();

    // Remove typing indicator
    chatBox.removeChild(typingDiv);

    if (response.ok) {
      const botDiv = document.createElement("div");
      botDiv.className = "message bot";
      botDiv.innerText = data.answer;
      chatBox.appendChild(botDiv);
    } else {
      const errorDiv = document.createElement("div");
      errorDiv.className = "message bot";
      errorDiv.innerText = `❌ Error: ${data.detail || "Failed to get response"}`;
      chatBox.appendChild(errorDiv);
    }

  } catch (err) {
    chatBox.removeChild(typingDiv);
    const errorDiv = document.createElement("div");
    errorDiv.className = "message bot";
    errorDiv.innerText = "❌ Server error. Please try again.";
    chatBox.appendChild(errorDiv);
    console.error("Error:", err);
  }

  button.disabled = false;
  chatBox.scrollTop = chatBox.scrollHeight;
}