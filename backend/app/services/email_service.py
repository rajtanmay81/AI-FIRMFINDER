import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from app.core.config import settings

def send_otp_email(email: str, otp: str):

    msg = MIMEMultipart()
    msg["From"] = settings.EMAIL_SENDER
    msg["To"] = email
    msg["Subject"] = "Your OTP for Enterprise AI"

    body = f"""
    <h2>Your OTP: {otp}</h2>
    <p>Valid for 5 minutes</p>
    """

    msg.attach(MIMEText(body, "html"))

    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()

    server.login(settings.EMAIL_SENDER, settings.EMAIL_PASSWORD)
    server.send_message(msg)
    server.quit()

    return True
