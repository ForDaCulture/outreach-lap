# email_generator.py
import os
from openai import OpenAI
import config

# Initialize the OpenAI client
try:
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
except Exception as e:
    print(f"  -> OpenAI client could not be initialized. Error: {e}")
    client = None

def generate_email(business_name, website_url, scraped_text):
    """
    Uses OpenAI's GPT model to generate a personalized cold email body.
    """
    if not client:
        print("  -> Cannot generate email because OpenAI client is not available.")
        return None

    # --- REVISED AND MORE FORCEFUL PROMPT ---
    prompt = f"""
    My name is {config.FROM_NAME}. My expertise is: "{config.EXPERTISE}".
    I am writing a cold email to a local business to offer a free, no-obligation website mockup.

    **Business Information:**
    - Name: {business_name}
    - Website: {website_url}
    - Scraped text for context: "{scraped_text}"

    **Task:**
    Write a personalized, friendly, and concise email body. It should be around 150 words.
    - Start with a personalized greeting (e.g., "Hello {business_name} Team,").
    - Mention something positive from their website to show you've done research.
    - Politely introduce the offer of a 100% free homepage mockup.
    - End with a question to encourage a reply (e.g., "Are you open to seeing the mockup?").

    **CRITICAL INSTRUCTION: Your response MUST be ONLY the body of the email.
    DO NOT include any closing remarks (like "Warm regards,") or ANY placeholder signature.
    The response must end immediately after the final sentence of the email body.
    
    BAD EXAMPLE (NEVER DO THIS):
    "...Are you open to seeing the mockup?
    
    Warm regards,
    [Your Name]"

    CORRECT EXAMPLE (DO THIS):
    "...Are you open to seeing the mockup?"
    """

    try:
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": "You are an assistant who writes clean, professional email bodies without any signatures or closings."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=300,
            temperature=0.7,
        )
        email_body = response.choices[0].message.content.strip()
        return email_body
    except Exception as e:
        print(f"  -> OpenAI Error generating email for {business_name}: {e}")
        return None