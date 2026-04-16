async function sendOTP() {
  const email = document.getElementById("email").value;

  if (!email) {
    alert("Please enter email");
    return;
  }

  try {
    const response = await fetch("http://127.0.0.1:8000/auth/send-otp", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({ email })
    });

    const text = await response.text(); // ✅ IMPORTANT
    console.log("OTP response:", text);

    if (!response.ok) {
      throw new Error(text);
    }

    alert("OTP sent successfully");
    window.location.href = "otp.html";

  } catch (error) {
    console.error("OTP error:", error);
    alert("Server error while sending OTP");
  }
}
