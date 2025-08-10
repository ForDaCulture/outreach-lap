# scraper.py
# Made more resilient and added phone number scraping.

import re
from urllib.parse import urljoin, urlparse
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.common.exceptions import WebDriverException
from typing import Tuple, List

def get_page_content(url: str) -> str:
    """Uses Selenium to get page content, handling JavaScript rendering."""
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36")
    
    driver = None
    try:
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=chrome_options)
        driver.set_page_load_timeout(30)
        driver.get(url)
        return driver.page_source
    except WebDriverException as e:
        # Catching broad WebDriverException which includes DNS errors
        print(f"   -> Selenium Error for {url}: {e.msg}")
        return ""
    finally:
        if driver:
            driver.quit()

def find_contact_page(soup: BeautifulSoup, base_url: str) -> str:
    """Finds links that likely lead to a contact or about page."""
    contact_keywords = ['contact', 'about', 'team', 'connect', 'email', 'locations']
    for link in soup.find_all('a', href=True):
        link_text = link.get_text(strip=True).lower()
        if any(keyword in link_text for keyword in contact_keywords):
            return urljoin(base_url, link['href'])
    return None

def find_emails(text: str) -> List[str]:
    """Extracts unique, valid emails from a block of text."""
    emails = re.findall(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,7}\b', text)
    priority = {e.lower() for e in emails if any(p in e.lower() for p in ['info@', 'contact@', 'hello@', 'sales@', 'support@'])}
    others = {e.lower() for e in emails} - priority
    final = [e for e in (list(priority) + list(others)) if not e.endswith(('.png', '.jpg', '.gif')) and '@sentry.' not in e]
    return final

def find_phones(text: str) -> List[str]:
    """Extracts unique phone numbers from a block of text."""
    # This regex finds various US phone number formats
    pattern = r'\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}'
    return list(set(re.findall(pattern, text)))

def scrape_website_for_info(url: str) -> Tuple[str, List[str], List[str]]:
    """
    Scrapes a website for text, emails, and phone numbers.
    """
    print(f"   -> Scraping {url} with Selenium...")
    homepage_content = get_page_content(url)
    if not homepage_content:
        return "", [], []

    soup = BeautifulSoup(homepage_content, "html.parser")
    for script_or_style in soup(["script", "style"]):
        script_or_style.decompose()
    homepage_text = soup.get_text(" ", strip=True)
    
    all_emails = find_emails(homepage_content)
    all_phones = find_phones(homepage_content)
    
    if not all_emails:
        print("   -> No emails on homepage, searching for contact page...")
        contact_url = find_contact_page(soup, url)
        if contact_url and urlparse(contact_url).netloc == urlparse(url).netloc:
            print(f"   -> Found contact page: {contact_url}")
            contact_page_content = get_page_content(contact_url)
            if contact_page_content:
                all_emails.extend(find_emails(contact_page_content))
                all_phones.extend(find_phones(contact_page_content))

    text_for_ai = ' '.join(homepage_text.split()[:1000])
    
    return text_for_ai, list(set(all_emails)), list(set(all_phones))
