# main.py
import os
import csv
import re
import argparse # Import argparse for command-line arguments
from datetime import datetime
from dotenv import load_dotenv

# --- Environment Setup ---
env_path = os.path.join(os.path.dirname(__file__), '.env')
if os.path.exists(env_path):
    load_dotenv(dotenv_path=env_path)
else:
    print("⚠️ WARNING: .env file not found. API keys and other secrets will not be loaded.")

# Local imports are loaded AFTER load_dotenv() has run.
import config
from business_finder import find_businesses
from scraper import scrape_website_for_info
from email_generator import generate_email
from sender import send_email

LOG_FILE = 'outreach_log.csv'

def load_processed_sites():
    """Reads the log file to prevent re-contacting sites."""
    if not os.path.exists(LOG_FILE):
        return set()
    try:
        with open(LOG_FILE, 'r', encoding='utf-8', newline='') as f:
            reader = csv.reader(f)
            try:
                next(reader) # Safely skip header
                return {row[1] for row in reader if row and len(row) > 1}
            except StopIteration:
                return set()
    except (IOError, csv.Error) as e:
        print(f"⚠️ Warning: Could not read {LOG_FILE}. Starting fresh. Error: {e}")
        return set()

def log_outreach(writer, name, site, contact_info, status):
    """Logs an outreach attempt to the CSV file."""
    timestamp = datetime.now().isoformat()
    writer.writerow([name, site, contact_info, status, timestamp])
    print(f"   -> Logged: {name} | Status: {status}")

def main(args):
    """Main execution pipeline for the outreach bot."""
    print(f"🚀 Starting Autonomous Outreach Bot for '{args.category}' in '{args.city}'...")
    config.validate_config()

    processed_sites = load_processed_sites()
    if processed_sites:
        print(f"   -> Loaded {len(processed_sites)} previously processed sites.")
    
    # Pass command-line arguments to the business finder
    businesses = find_businesses(args.city, args.category, args.max_leads)
    print(f"   -> Found {len(businesses)} potential businesses to contact.")
    
    with open(LOG_FILE, 'a', encoding='utf-8', newline='') as csvfile:
        writer = csv.writer(csvfile)
        if csvfile.tell() == 0:
            writer.writerow(["Business Name", "Website", "Contact Info", "Status", "Timestamp"])

        for name, site in businesses:
            if not site or site in processed_sites:
                continue
            
            print(f"\n--- Processing: {name} ({site}) ---")
            
            content, emails, phones = scrape_website_for_info(site)
            
            contact_info = emails[0] if emails else (phones[0] if phones else None)

            if not contact_info:
                log_outreach(writer, name, site, "N/A", "No Contact Info Found")
                processed_sites.add(site)
                continue

            # Only generate emails if an email address was found
            if not emails:
                log_outreach(writer, name, site, contact_info, "Phone Found, No Email")
                processed_sites.add(site)
                continue

            target_email = emails[0]
            print(f"   -> Found email: {target_email}. Generating content...")
            
            email_body = generate_email(name, site, content)
            
            if not email_body:
                log_outreach(writer, name, site, target_email, "AI Gen Failed")
                processed_sites.add(site)
                continue
            
            subject = f"A quick question about {name}'s website"
            
            if config.HUMAN_IN_THE_LOOP:
                print("\n" + "="*20 + " EMAIL PREVIEW " + "="*20)
                print(f"TO: {target_email}")
                print(f"SUBJECT: {subject}")
                print(email_body + config.MY_SIGNATURE)
                print("="*57)
                
                try:
                    approval = input(">>> Send this email? (y/n/exit): ").lower().strip()
                except (EOFError, KeyboardInterrupt):
                    print("\n   -> User interrupted. Exiting.")
                    break
                
                if approval == 'exit':
                    break
                if approval != 'y':
                    log_outreach(writer, name, site, target_email, "Skipped by User")
                    processed_sites.add(site)
                    continue

            sent_successfully = send_email(target_email, subject, email_body)
            status = "Sent" if sent_successfully else "Send Failed"
            log_outreach(writer, name, site, target_email, status)
            processed_sites.add(site)

    print("\n✅ Outreach campaign complete!")

if __name__ == "__main__":
    # Setup command-line argument parsing
    parser = argparse.ArgumentParser(description="Automated Cold Email Outreach Bot")
    parser.add_argument("--city", type=str, default="Nashua, NH", help="The city or area to search in.")
    parser.add_argument("--category", type=str, default="small businesses", help="The type of business to search for.")
    parser.add_argument("--max-leads", type=int, default=25, help="The maximum number of leads to process.")
    
    parsed_args = parser.parse_args()
    main(parsed_args)
