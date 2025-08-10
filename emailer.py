import os
import smtplib
from email.message import EmailMessage
from typing import Optional
from email.utils import formataddr

SMTP_HOST = os.getenv('SMTP_HOST', '')
SMTP_PORT = int(os.getenv('SMTP_PORT', '587') or 587)
SMTP_USER = os.getenv('SMTP_USER', '')
SMTP_PASS = os.getenv('SMTP_PASS', '')

def can_send_via_smtp() -> bool:
    return bool(SMTP_HOST and SMTP_USER and SMTP_PASS)

def build_custom_message(to_email: str, subject: str, body: str, from_name: str, from_email: str, reply_to: Optional[str]=None) -> EmailMessage:
    msg = EmailMessage()
    msg['Subject'] = subject
    msg['From'] = formataddr((from_name, from_email))
    msg['To'] = to_email
    if reply_to:
        msg['Reply-To'] = reply_to
    msg.set_content(body)
    return msg

def send_email_smtp(msg: EmailMessage):
    with smtplib.SMTP(SMTP_HOST, SMTP_PORT, timeout=30) as s:
        s.ehlo()
        s.starttls()
        s.login(SMTP_USER, SMTP_PASS)
        s.send_message(msg)

# helper to send with customization
def send_customized(to_email: str, subject: str, body: str, from_name: str, from_email: str, reply_to: Optional[str]=None):
    msg = build_custom_message(to_email, subject, body, from_name, from_email, reply_to)
    if can_send_via_smtp():
        send_email_smtp(msg)
        return True
    else:
        # fallback: print to console (approval mode)
        print('SMTP not configured. Email preview below:')
        print('---')
        print('To:', to_email)
        print('Subject:', subject)
        print('From:', formataddr((from_name, from_email)))
        print(body)
        print('---')
        return False
