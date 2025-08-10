import os
from typing import Dict, Optional
from jinja2 import Environment, FileSystemLoader
from pathlib import Path
env = Environment(loader=FileSystemLoader(str(Path(__file__).parent / 'templates')))

USE_OPENAI = os.getenv('USE_OPENAI', '0') == '1'

# Local fallback templating
def simple_observation(summary: Dict) -> str:
    obs = []
    text = (summary.get('main_text') or '').lower()
    if 'portfolio' in text:
        obs.append('your portfolio is shown — we can make it easier to convert visitors')
    if 'book' in text:
        obs.append('I see online booking features — great for conversions')
    if not summary.get('emails'):
        obs.append('I couldn\'t find a public email — adding one helps')
    if not summary.get('phones'):
        obs.append('a visible phone number helps mobile customers')
    if not obs:
        obs.append('some messaging and speed improvements could help')
    return '; '.join(obs)

def generate_email_local(summary: Dict, sender_name='Your Name', sender_email='you@example.com'):
    tpl = env.get_template('outreach_template.txt')
    observation = simple_observation(summary)
    quick_wins = 'faster page loads; clearer call-to-action; basic security updates'
    rendered = tpl.render(
        business_name=summary.get('business_name') or summary.get('domain'),
        url=summary.get('url'),
        observation=observation,
        quick_wins=quick_wins,
        sender_name=sender_name,
        sender_email=sender_email,
        contact_name=None
    )
    lines = rendered.splitlines()
    subject = lines[0].replace('Subject:','').strip()
    body = '\n'.join(lines[1:]).strip()
    return {'subject':subject, 'body':body}

# OpenAI integration uses email_generator.py which wraps the client call
def generate_email_openai(summary: Dict, sender_name='Your Name', sender_email='you@example.com'):
    try:
        from email_generator import generate_email as gen
        body = gen(summary.get('business_name') or summary.get('domain'),
                   summary.get('url'), summary.get('main_text') or '')
        if not body:
            return generate_email_local(summary, sender_name, sender_email)
        # The OpenAI generator returns only the body per instruction. Create a default subject
        subject = f"Quick free homepage mockup for {summary.get('business_name') or summary.get('domain')}"
        return {'subject':subject, 'body':body}
    except Exception as e:
        print('OpenAI generation failed, falling back to local template:', e)
        return generate_email_local(summary, sender_name, sender_email)

def generate_email(summary: Dict, sender_name='Your Name', sender_email='you@example.com'):
    if USE_OPENAI:
        return generate_email_openai(summary, sender_name, sender_email)
    return generate_email_local(summary, sender_name, sender_email)
