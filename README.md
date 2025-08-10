## Automated Outreach Bot
This project is a Python-based autonomous bot designed to find local businesses, analyze their websites for potential improvements, and generate personalized cold outreach emails to offer web design and cybersecurity services. It features a "human-in-the-loop" approval process to ensure the quality of all communications.

## 🚀 Current Status & Where We Stand
The project is fully functional and has successfully moved from initial development and bug-fixing into a stable, operational state.

## Completed Milestones:

Lead Generation: The bot successfully uses the SerpApi service to find local businesses based on a given city and category.

Dynamic Scraping: It uses Selenium to scrape websites, handling JavaScript-heavy pages to find contact information (emails and phone numbers).

AI-Powered Content: It leverages the OpenAI API (GPT-4o) to generate personalized, high-quality email bodies based on the scraped website content.

Flexible Sending: The bot can send emails via a standard SMTP server (like Gmail with an App Password).

Human-in-the-Loop: Includes a crucial command-line prompt for you to approve, deny, or edit each email before it's sent.

Persistent Logging: All outreach attempts are logged in outreach_log.csv to prevent duplicate contacts and track campaign progress.

Targeted Searches: You can now run the bot with command-line flags (--city, --category, --max-leads) to easily target different markets and trades.

Current State: The core pipeline is robust. The main focus now shifts from fixing bugs to optimizing the outreach strategy and scaling operations.

🔧 Setup & Installation
Clone the Repository:

git clone https://github.com/ForDaCulture/outreach-lap.git
cd outreach-lap

Create a Virtual Environment:

python -m venv venv
source venv/bin/activate  # On Windows, use `venv\Scripts\activate`

Install Dependencies:

pip install -r requirements.txt

Configure Environment Variables:

Create a file named .env in the project root.

Copy the contents of .env.example into it.

Fill in your secret keys for OPENAI_API_KEY, SERPAPI_KEY, and your SMTP_ credentials.

⚙️ How to Run the Bot
You can run the bot from your terminal using command-line flags to specify your target audience.

Default Search (small businesses in Nashua, NH):

python main.py

Targeted Search (e.g., for plumbers in Austin, TX):

python main.py --city "Austin, TX" --category "plumbing" --max-leads 50

Command-Line Arguments:
--city: The city or area to search in (e.g., "Boston, MA").

--category: The type of business to search for (e.g., "roofing contractors").

--max-leads: The maximum number of businesses to process in a single run.

🗺️ Project Roadmap
The following are potential next steps to enhance the bot's functionality and effectiveness.

Short-Term (Next Steps)
Integrate SendGrid Sending: Finalize the transition to SendGrid for more reliable email delivery and analytics (open/click tracking).

Advanced Scraping Logic: Improve the scraper to identify specific "pain points" (e.g., no SSL certificate, slow load times, outdated copyright) and feed these directly into the AI prompt for even more personalized emails.

Email Template Variants: Create multiple email templates in email_generator.py and have the AI choose the best one based on the business type or identified pain points.

Medium-Term
Web-Based UI: Develop a simple web interface (using Flask or Django) to replace the command-line approval process. This would allow for easier management, editing, and scheduling of outreach campaigns.

Automated Follow-ups: Implement a system to send a polite follow-up email if no response is received after 7-10 days. This would be tracked in the outreach_log.csv.

CRM Integration: Add functionality to automatically push successful contacts (those who reply) into a CRM like HubSpot or a simple Google Sheet for manual follow-up.

Long-Term
Multi-Platform Scraping: Expand lead generation beyond Google Maps to include other directories like Yelp, Yellow Pages, or industry-specific sites.

Performance Analytics Dashboard: In the web UI, build a dashboard to visualize campaign performance: emails sent, open rates, reply rates, and leads generated per category.