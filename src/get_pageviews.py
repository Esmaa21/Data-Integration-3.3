"""Download table B: monthly views of the German Wikipedia articles of our five artists.

Run from the project folder:   python src/get_pageviews.py

Source: Wikimedia Analytics API (Pageviews), CC0 1.0, https://doc.wikimedia.org/analytics-api
Each request is sent once; the JSON answers are cached unchanged in data/raw/pageviews/.
We download agent=user (people) and agent=all-agents (people + bots), so that
cleaning can check one against the other.
"""
import os
import time
from datetime import datetime, timezone
from pathlib import Path

import requests

ARTICLES = {
    "Taylor Swift": "Taylor_Swift",
    "Ed Sheeran": "Ed_Sheeran",
    "Elton John": "Elton_John",
    "Bruce Springsteen": "Bruce_Springsteen",
    "Lady Gaga": "Lady_Gaga",
}
PROJECT = "de.wikipedia"
START, END = "20170101", "20260131"  # 01/2017-01/2026
AGENTS = ["user", "all-agents"]
CONTACT = os.environ.get("SCRAPER_CONTACT", "https://github.com/Esmaa21/Data-Integration-3.3")
HEADERS = {"User-Agent": f"DIS33-Pageviews/1.0 (TH Koeln student project; {CONTACT})"}
API = "https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article"
RAW = Path(__file__).resolve().parent.parent / "data" / "raw" / "pageviews"


def main():
    RAW.mkdir(parents=True, exist_ok=True)
    log = []
    for artist, article in ARTICLES.items():
        for agent in AGENTS:
            out = RAW / f"{article}__{agent}.json"
            if out.exists():
                print("cached ", out.name)
                continue
            url = f"{API}/{PROJECT}/all-access/{agent}/{article}/monthly/{START}/{END}"
            r = requests.get(url, headers=HEADERS, timeout=30)
            r.raise_for_status()
            out.write_text(r.text, encoding="utf-8")
            log.append(f"{datetime.now(timezone.utc).isoformat(timespec='seconds')},{url},{r.status_code}")
            print("fetched", out.name)
            time.sleep(1)
    if log:
        with open(RAW / "download_log.csv", "a", encoding="utf-8") as f:
            f.write("\n".join(log) + "\n")


if __name__ == "__main__":
    main()
