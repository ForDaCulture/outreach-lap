# business_finder.py
# Fixed the API key handling to resolve the 400 Bad Request error.

import requests
import re
import config

def clean_business_name(name: str) -> str:
    """Removes common corporate suffixes for a more personal greeting."""
    if not name:
        return "Valued Business"
    suffixes = r"\b(LLC|Inc|Incorporated|Ltd|Corp|Company|Co|Group|Enterprises|Partners|Associates)\b"
    cleaned = re.sub(suffixes, "", name, flags=re.IGNORECASE).strip(" ,.")
    return cleaned if cleaned else name

def find_businesses(city: str, category: str, max_results: int):
    """Finds local businesses using SerpAPI, paginating through results."""
    if not config.SERPAPI_KEY:
        print("   -> FATAL ERROR: SerpAPI key not found in .env file.")
        return []

    search_query = f"{category} in {city}"
    print(f"   -> Searching for: '{search_query}'")

    url = "https://serpapi.com/search"
    params = {
        "engine": "google_maps",
        "q": search_query,
        "type": "search",
        "api_key": config.SERPAPI_KEY # This now correctly uses the key from the config
    }

    results = []
    page_num = 0
    
    while len(results) < max_results:
        params["start"] = page_num * 20 
        
        try:
            resp = requests.get(url, params=params, timeout=20)
            resp.raise_for_status() 
            data = resp.json()

            local_results = data.get("local_results", [])
            if not local_results:
                print("   -> No more results found.")
                break

            for place in local_results:
                if len(results) >= max_results:
                    break
                raw_name = place.get("title")
                website = place.get("website")
                if raw_name and website:
                    cleaned_name = clean_business_name(raw_name)
                    if not any(r[1] == website for r in results):
                         results.append((cleaned_name, website))
            
            if "next" not in data.get("serpapi_pagination", {}):
                break
            
            page_num += 1

        except requests.exceptions.RequestException as e:
            print(f"   -> SerpAPI Network Error: {e}")
            break
            
    return results[:max_results]
