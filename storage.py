import csv
import os
from typing import Dict

LOG_FILE = "outreach_log.csv"
FIELDNAMES = ["url", "business_name", "email", "status", "notes", "timestamp"]

def ensure_log():
    if not os.path.exists(LOG_FILE):
        with open(LOG_FILE, "w", newline='', encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
            writer.writeheader()

def read_logged_urls() -> set:
    ensure_log()
    seen = set()
    with open(LOG_FILE, newline='', encoding="utf-8") as f:
        for row in csv.DictReader(f):
            seen.add(row.get("url"))
    return seen

def append_log(entry: Dict[str, str]):
    ensure_log()
    with open(LOG_FILE, "a", newline='', encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writerow(entry)
