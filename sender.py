# sender.py
# This version is configured to use the SendGrid API with better error reporting.

import os
import re
import sendgrid
from sendgrid.helpers.mail import Mail
import config

# Initialize the SendGrid client only if the key exists
sg = None
SENDGRID_API_KEY = os.getenv("SENDGRID_API_KEY")

if SENDGRID_API_KEY:
    try:
        sg = sendgrid.SendGridAPIClient(api_key=SENDGRID_API_KEY)
    except Exception as e:
        print(f"  -> SendGrid client could not be initialized. Error: {e}")
else:
    print("  -> SENDGRID_API_KEY not found in .env file. Sending will be skipped.")


def send_email(to_email: str, subject: str, body: str) -> bool:
    """Constructs and sends an email using the SendGrid client."""
    if not sg:
        print(f"  -> Cannot send email to {to_email} because SendGrid client is not available.")
        return False

    # Combine the AI-generated body with the standard signature from your config file.
    full_html_content = body + config.MY_SIGNATURE

    # Create a clean plain-text version for email clients that don't support HTML
    plain_text_body = re.sub('<br/?>', '\n', full_html_content)
    plain_text_body = re.sub('<.*?>', '', plain_text_body) # Strip other HTML tags

    # Create the email message object.
    message = Mail(
        from_email=(config.FROM_EMAIL, config.FROM_NAME),
        to_emails=to_email,
        subject=subject,
        html_content=full_html_content,
        plain_text_content=plain_text_body # Set the plain text version
    )
    
    try:
        # Attempt to send the email.
        response = sg.send(message)
        if 200 <= response.status_code < 300:
            print(f"   -> ✅ Email successfully sent to {to_email} (Status: {response.status_code})")
            return True
        else:
            # Print more detailed error info from SendGrid
            print(f"   -> ❌ SendGrid Error sending to {to_email}. Status: {response.status_code}")
            print(f"   -> Response Body: {response.body}")
            print("   -> Tip: This is likely because your 'From' email is not verified. See Settings > Sender Authentication in SendGrid.")
            return False
    except Exception as e:
        # Provide a specific error message if sending fails.
        print(f"   -> ❌ SendGrid Exception sending email to {to_email}: {e}")
        return False
