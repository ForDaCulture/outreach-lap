# config.py
# Simplified to remove hardcoded search terms.

import os

# --- Review & Automation ---
HUMAN_IN_THE_LOOP = True

# --- Sender Identity (Personalization) ---
FROM_NAME = os.getenv("FROM_NAME", "Justin @ Data Wizards")
FROM_EMAIL = os.getenv("SMTP_USER") or os.getenv("FROM_EMAIL") 
YOUR_TITLE = "Cybersecurity & Web Design Specialist"
YOUR_PORTFOLIO_URL = "https://retrohacker-portfolio.vercel.app/"

# --- AI Prompt Configuration ---
EXPERTISE = (
    "I have over 10 years of professional experience in both cybersecurity and "
    "modern web design. My work focuses on creating secure, visually engaging, "
    "and highly optimized websites that drive measurable increases in traffic, "
    "customer engagement, and revenue. I specialize in blending cutting-edge "
    "design with robust security practices."
)

# --- API Keys (Loaded from .env by main.py) ---
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
SERPAPI_KEY = os.getenv("SERPAPI_KEY")
SMTP_HOST = os.getenv("SMTP_HOST")
SMTP_PORT = int(os.getenv("SMTP_PORT", 587))
SMTP_USER = os.getenv("SMTP_USER")
SMTP_PASS = os.getenv("SMTP_PASS")

# --- Dynamically Generated Signature ---
MY_SIGNATURE = f"""
<br><br>Warm regards,<br><br>
{FROM_NAME}<br>
{YOUR_TITLE}<br>
<a href="{YOUR_PORTFOLIO_URL}" style="color: #1a0dab; text-decoration: none;">My Portfolio</a>
"""

def validate_config():
    """Checks that essential configuration variables are set."""
    if not OPENAI_API_KEY:
        print("⚠️ WARNING: OPENAI_API_KEY is not set in your .env file.")
    if not SERPAPI_KEY:
        print("⚠️ WARNING: SERPAPI_KEY is not set in your .env file.")
    if not all([SMTP_HOST, SMTP_PORT, SMTP_USER, SMTP_PASS]):
        print("⚠️ WARNING: SMTP settings are not fully configured. Emails will be printed to the console instead of sent.")
