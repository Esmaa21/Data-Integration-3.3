"""Scrape the concert tables of the Wikipedia tour articles of our five artists.

Run from the project folder with YOUR e-mail (it goes into the User-Agent, not into Git):
    SCRAPER_CONTACT="you@example.org" python src/scrape_tours.py
If you need to scrape only some artists:
    SCRAPER_CONTACT="you@example.org" python src/scrape_tours.py "Ed Sheeran" "Elton John"

Politeness:
- User-Agent with contact, timeout, 2 s pause after every download
- robots.txt is checked before every download
- 429/503: wait and retry; other HTTP errors stop the script

Output:
- Each article page is downloaded once and cached unchanged in data/raw/html/.
  A second run only reads robots.txt and the cache.
- Every concert table is saved as the page shows it in data/raw/tables/,
  one CSV per table, with its original column headers.
- Cells that the page merged over several rows (rowspan, e.g. one attendance
  figure for two nights) are repeated on every row and listed in the column
  _rowspan_copied, so cleaning can avoid counting them twice. pd.read_html()
  also repeats them, but does not say which ones are copies: that is why we
  read the tables with Beautiful Soup (expand()).
- data/raw/provenance.csv records URL, revision id and download time
  (= the time robots.txt was checked).
"""
import json
import os
import re
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote
from urllib.robotparser import RobotFileParser

import pandas as pd
import requests
from bs4 import BeautifulSoup

# Our five artists (team README) and their tours in 01.2017-01.2026: 9 pages.
PAGES = {
    "Taylor Swift": ["Reputation Stadium Tour", "The Eras Tour"],
    "Bruce Springsteen": ["Springsteen and E Street Band 2023–2025 Tour"],
    "Ed Sheeran": ["÷ Tour", "+−=÷× Tour"],   # − = minus sign, as in the article title
    "Elton John": ["Farewell Yellow Brick Road"],
    "Lady Gaga": ["Joanne World Tour", "The Chromatica Ball", "The Mayhem Ball"],
}

BASE = "https://en.wikipedia.org/wiki/"
ROBOTS_URL = "https://en.wikipedia.org/robots.txt"
AGENT = "DIS33-TourScraper/1.0"
CONTACT = os.environ.get("SCRAPER_CONTACT")       # the e-mail of whoever runs the scraper
HEADERS = {"User-Agent": f"{AGENT} (contact: {CONTACT})"}
PAUSE = 2  # seconds between requests
ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"
HTML_DIR = RAW / "html"
TABLE_DIR = RAW / "tables"

def slug(text):
    # Names with non-Latin characters (e.g. "÷ Tour", "+−=÷× Tour") would all
    # become "Tour". Percent-encode them first so every page gets its own file.
    if not text.isascii():
        text = quote(text, safe="")
    return re.sub(r"[^A-Za-z0-9]+", "_", text).strip("_")

def fetch(url, retries=3):
    # Identify yourself, always set a timeout,
    # 429/503: back off and retry, other errors: fail loudly
    for attempt in range(retries):
        response = requests.get(url, headers=HEADERS, timeout=10)
        if response.status_code in (429, 503):    # too many requests / overloaded
            time.sleep(30 * (attempt + 1))         # back off, then retry
            continue
        response.raise_for_status()               # other 4xx/5xx: stop
        return response
    raise RuntimeError(f"Giving up on {url}")

def get_page(title, robots):
    """Download the article page only if it is not cached yet.

    Why the HTML page and not an API? robots.txt of Wikipedia
    disallows /w/ (and so /w/api.php) and /api/ for all user agents, but allows
    /wiki/<article>. main() checks this with RobotFileParser before every download."""

    html_path = HTML_DIR / f"{slug(title)}.html"
    meta_path = HTML_DIR / f"{slug(title)}.meta.json"
    if html_path.exists() and meta_path.exists():
        return html_path.read_text(encoding="utf-8"), json.loads(meta_path.read_text(encoding="utf-8"))
    url = BASE + quote(title.replace(" ", "_"), safe="")
    if not robots.can_fetch(AGENT, url):
        raise SystemExit(f"robots.txt does not allow {url}")
    response = fetch(url)  # follows redirects
    html = response.text
    page = re.search(r'"wgPageName":"([^"]+)"', html)
    rev = re.search(r'"wgRevisionId":(\d+)', html)
    name = json.loads(f'"{page.group(1)}"') if page else title
    meta = {"title_requested": title, "title": name.replace("_", " "),
            "revid": int(rev.group(1)) if rev else None,
            "url": BASE + quote(name, safe=""),
            "downloaded_utc": datetime.now(timezone.utc).isoformat(timespec="seconds")}
    html_path.write_text(html, encoding="utf-8")
    meta_path.write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
    time.sleep(max(PAUSE, robots.crawl_delay(AGENT) or 0))   # be polite
    return html, meta

def cell_text(cell):
    for sup in cell.select("sup.reference, sup.noprint, span.mw-ref, style, .sortkey, [style*='display:none']"):
        sup.decompose()
    for br in cell.find_all("br"):
        br.replace_with(" ")
    return re.sub(r"\s+", " ", cell.get_text(" ")).strip()

def expand(table):
    """Turn an HTML table into a grid, resolving rowspan/colspan.
    Returns header (list), rows (list of lists) and copied (list of sets of col idx)."""
    grid, copied, pending = [], [], {}
    header_rows = []
    for tr in table.find_all("tr"):
        cells = tr.find_all(["th", "td"], recursive=False)
        if not cells:
            continue
        row, cp, col = [], set(), 0
        it = iter(cells)
        nxt = next(it, None)
        while nxt is not None or any(c >= col for c in pending):
            if col in pending:
                txt, left = pending[col]
                row.append(txt); cp.add(col)
                pending[col][1] -= 1
                if pending[col][1] == 0:
                    del pending[col]
                col += 1
                continue
            if nxt is None:
                break
            txt = cell_text(nxt)
            cs = int(re.sub(r"\D", "", nxt.get("colspan", "1")) or 1)
            rs = int(re.sub(r"\D", "", nxt.get("rowspan", "1")) or 1)
            for k in range(cs):
                row.append(txt)
                if rs > 1:
                    pending[col] = [txt, rs - 1]
                col += 1
            nxt = next(it, None)
        # header = the leading rows made only of <th>; later all-<th> rows are data
        # (Wikipedia puts the date of a show in a <th>).
        is_header = all(c.name == "th" for c in cells) and not grid and (
            not header_rows or len(cells) > 1)
        if is_header:
            header_rows.append(row)
        else:
            grid.append(row); copied.append(cp)
    if not header_rows:
        return None, [], []
    # combine multi-level headers: "Attendance" + "Sold" -> "Attendance Sold"
    width = max(len(r) for r in header_rows)
    header = []
    for i in range(width):
        parts = []
        for hr in header_rows:
            if i < len(hr) and hr[i] and hr[i] not in parts:
                parts.append(hr[i])
        header.append(" ".join(parts) or f"col{i}")
    return header, grid, copied

def table_kind(header):
    """'shows', 'cancelled' or None. Skips venue records, awards, set lists."""
    h = " ".join(header).lower()
    if "date" not in h or "venue" not in h or "description" in h:
        return None
    # Elton John's page heads the column "Cause" instead of "Reason"
    return "cancelled" if ("reason" in h or "cause" in h) else "shows"

def main(artists=None):
    if not CONTACT or "@" not in CONTACT or not CONTACT.isascii():
        raise SystemExit('Set SCRAPER_CONTACT to your e-mail first, e.g.\n'
                         '  SCRAPER_CONTACT="you@example.org" python src/scrape_tours.py')
    TABLE_DIR.mkdir(parents=True, exist_ok=True)
    HTML_DIR.mkdir(parents=True, exist_ok=True)

    # robots.txt: fetch it ourselves (with our User-Agent) and parse it (lecture 5, slide 39)
    robots = RobotFileParser()
    robots.parse(fetch(ROBOTS_URL).text.splitlines())
    prov = []
    for artist, titles in PAGES.items():
        if artists and artist not in artists:
            continue
        for title in titles:
            html, meta = get_page(title, robots)  # page missing or renamed: the error stops the script
            soup = BeautifulSoup(html, "lxml")
            n = 0
            for t_no, table in enumerate(soup.select("table.wikitable")):
                header, rows, copied = expand(table)
                kind = table_kind(header) if header else None
                if kind is None:
                    continue
                # Elton John's 2020 table has only "Date" as header; the year is in the
                # caption ("List of 2020 concerts"). Add it, like the other headers "Date (2018)".
                cap = table.find("caption")
                year = re.search(r"\b(?:19|20)\d{2}\b", cap.get_text(" ")) if cap else None
                if year and header[0].lower() == "date":
                    header = [f"Date ({year.group(0)})"] + header[1:]
                width = len(header)
                rows = [(r + [""] * width)[:width] for r in rows]
                df = pd.DataFrame(rows, columns=header, dtype="str")
                df.insert(0, "_rowspan_copied", [";".join(header[c] for c in sorted(cp) if c < width) for cp in copied])
                df.insert(0, "_row", range(1, len(df) + 1))
                df.insert(0, "_kind", kind)
                df.insert(0, "_table", t_no)
                df.insert(0, "_page", meta["title"])
                df.insert(0, "_artist", artist)
                out = TABLE_DIR / f"{slug(artist)}__{slug(meta['title'])}__t{t_no}.csv"
                df.to_csv(out, index=False)
                n += 1
                print(f"{artist} / {meta['title']} table {t_no} ({kind}): {len(df)} rows, columns {header}")
            if n == 0:  # after every run, check counts
                raise SystemExit(f"{artist} / {title}: no concert table found. Has the page changed?")
            prov.append({"artist": artist, **meta, "concert_tables": n})
    prov_file = RAW / "provenance.csv"
    old = pd.read_csv(prov_file) if prov_file.exists() else pd.DataFrame()
    new = pd.DataFrame(prov)
    if not old.empty:
        old = old[~old["title_requested"].isin(new["title_requested"])]
    pd.concat([old, new], ignore_index=True).to_csv(prov_file, index=False)
    print(f"\nDone. Tables in {TABLE_DIR}, provenance in {RAW / 'provenance.csv'}")


if __name__ == "__main__":
    main(sys.argv[1:] or None)