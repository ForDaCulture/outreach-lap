# test_env.py
from dotenv import load_dotenv
import os

load_dotenv()

print("🔍 Debugging .env file loading...\n")

print(f"SENDGRID_API_KEY: '{os.getenv('SENDGRID_API_KEY')}'")
print(f"FROM_NAME:        '{os.getenv('FROM_NAME')}'")
print(f"SMTP_USER:        '{os.getenv('SMTP_USER')}'")
print(f"SMTP_PASS:        '{os.getenv('SMTP_PASS')}'")
print(f"OPENAI_API_KEY:   '{os.getenv('OPENAI_API_KEY')}'")
print(f"SERPAPI_KEY:      '{os.getenv('SERPAPI_KEY')}'")

print("\n✅ If any of these are 'None' or empty, check your .env file and path.")