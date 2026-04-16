async function sendOTP() {

  const email = document.getElementById("email").value;

  const res = await fetch("http://127.0.0.1:8000/auth/send-otp", {
    method: "POST",
    headers: {"Content-Type":"application/json"},
    body: JSON.stringify({email})
  });

  if(res.ok){
    sessionStorage.setItem("email", email);
    window.location = "otp.html";
  } else {
    alert("failed");
  }
}
