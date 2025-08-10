import os
from typing import List
import time
import requests
from bs4 import BeautifulSoup
from urllib.parse import quote_plus
from serpapi import GoogleSearch

USE_SERPAPI = os.getenv("USE_SERPAPI", "0") == "1"
SERPAPI_KEY = os.getenv("SERPAPI_KEY", "")

HEADERS = {
    "User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"
}

def google_search_urls(query: str, max_results=10, pause=1.0) -> List[str]:
    q = quote_plus(query)
    url = f"https://www.google.com/search?q={q}&num={max_results}"
    resp = requests.get(url, headers=HEADERS, timeout=15)
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, "html.parser")
    links = []
    for a in soup.select("a"):
        href = a.get('href', '')
        if href.startswith("/url?q="):
            raw = href.split("/url?q=")[1].split("&sa=U")[0]
            if raw.startswith("http"):
                links.append(raw)
    seen = []
    for u in links:
        if u not in seen:
            seen.append(u)
        if len(seen) >= max_results:
            break
    time.sleep(pause)
    return seen

def serpapi_search_urls(query: str, max_results=10) -> List[str]:
    if not SERPAPI_KEY:
        raise RuntimeError("SERPAPI_KEY not set")
    params = {
        "engine": "google_maps",
        "q": query,
        "api_key": SERPAPI_KEY,
        "hl": "en"
    }
    search = GoogleSearch(params)
    results = search.get_dict()
    urls = []
    # serpapi google_maps returns 'local_results' or 'places_results' with 'website'
    for k in ('local_results','places_results','local_results'):
        if k in results:
            for item in results.get(k, []):
                website = item.get('website') or item.get('link')
                if website:
                    urls.append(website)
    # fallback to organic results if any
    if not urls and 'organic_results' in results:
        for item in results['organic_results']:
            link = item.get('link')
            if link:
                urls.append(link)
    return urls[:max_results]

def generate_leads(city: str, category: str, max_results=20):
    query = f"{category} in {city} -facebook -instagram -youtube"
    if USE_SERPAPI:
        try:
            return serpapi_search_urls(query, max_results=max_results)
        except Exception as e:
            print("SerpAPI failed, falling back to scraping Google: ", e)
    return google_search_urls(query, max_results=max_results)
