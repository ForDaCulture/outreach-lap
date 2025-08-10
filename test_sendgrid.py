# test_sendgrid.py
import os
from dotenv import load_dotenv  # ← Add this!
from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail
import sys
# Load environment variables
load_dotenv()
print(f"🎯 Using Python: {sys.executable}\n")
SENDGRID_API_KEY = os.getenv("SENDGRID_API_KEY")
FROM_EMAIL = os.getenv("FROM_EMAIL", os.getenv("SMTP_USER"))  # fallback
TO_EMAIL = "your_email@yourdomain.com"  # ← Change to your real email

print(f"📤 Sending test email from: {FROM_EMAIL}")
print(f"📬 To: {TO_EMAIL}")
print(f"🔑 Key loaded: {'Yes' if SENDGRID_API_KEY else 'No'}")

if not SENDGRID_API_KEY:
    print("❌ SENDGRID_API_KEY is missing")
if not FROM_EMAIL:
    print("❌ FROM_EMAIL is missing")

message = Mail(
    from_email=FROM_EMAIL,
    to_emails=TO_EMAIL,
    subject="Test: Outreach Bot Working?",
    html_content="""
        <h2>Hello from your outreach bot!</h2>
        <p>This is a test to confirm SendGrid is working.</p>
        <br><br>
        Warm regards,<br>
        Justin @ Data Wizards<br>
        <a href="https://retrohacker-portfolio.vercel.app/">My Portfolio</a>
    """
)

try:
    sg = SendGridAPIClient(api_key=SENDGRID_API_KEY)
    response = sg.send(message)
    print(f"✅ Success! Status code: {response.status_code}")
    print("👉 Check your inbox (and spam folder)!")
except Exception as e:
    print(f"❌ SendGrid error: {e}")