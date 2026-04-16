const API_URL = "http://127.0.0.1:8000";

async function selectRole(role) {
  const email = sessionStorage.getItem("email");

  if (!email) {
    alert("❌ Session expired. Please login again.");
    window.location.href = "index.html";
    return;
  }

  if (role === "employee") {
    const password = prompt("🔐 Enter employee password:");

    if (!password) {
      alert("❌ Password is required for employee access");
      return;
    }

    try {
      const response = await fetch(`${API_URL}/role/select`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          email: email,
          role: role,
          password: password
        })
      });

      const data = await response.json();

      if (!response.ok) {
        alert(`❌ Error: ${data.detail || "Invalid employee password"}`);
        return;
      }

    } catch (err) {
      console.error("Error:", err);
      alert("❌ Server error");
      return;
    }
  }

  sessionStorage.setItem("user_type", role);
  window.location.href = "chat.html";
}