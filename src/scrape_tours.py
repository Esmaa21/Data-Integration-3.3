"""Scrape the concert tables of the Wikipedia tour articles of our five artists.

Run from the project folder:   python src/scrape_tours.py

- Each article page (https://en.wikipedia.org/wiki/...) is downloaded ONCE and
  cached unchanged in data/raw/html/. A second run sends no request.
- Every concert table is saved as the page shows it in data/raw/tables/,
  one CSV per table, with its original column headers.
- Cells that the page merged over several rows (rowspan, e.g. one attendance
  figure for two nights) are repeated on every row, as the page shows them,
  and listed in the column _rowspan_copied so cleaning can avoid counting
  them twice.
- data/raw/provenance.csv records URL, revision id and download time.
"""
import json
import os
import re
import time
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd
import requests
from urllib.parse import quote
from bs4 import BeautifulSoup

# Our five artists (team README) and their tours in 01/2017-01/2026: 9 pages.
# Run only your own artists with:  python src/scrape_tours.py "Taylor Swift" "Bruce Springsteen"
PAGES = {
    "Taylor Swift": ["Reputation Stadium Tour", "The Eras Tour"],
    "Bruce Springsteen": ["Springsteen and E Street Band 2023–2025 Tour"],
    "Ed Sheeran": ["÷ Tour", "+−=÷× Tour"],   # − = minus sign, as in the article title
    "Elton John": ["Farewell Yellow Brick Road"],
    "Lady Gaga": ["Joanne World Tour", "The Chromatica Ball", "The Mayhem Ball"],
}

BASE = "https://en.wikipedia.org/wiki/"
# Wikipedia asks for a descriptive User-Agent with contact details.
# Put your TH Köln e-mail here (or set the environment variable SCRAPER_CONTACT).
CONTACT = os.environ.get("SCRAPER_CONTACT", "https://github.com/Esmaa21/Data-Integration-3.3")
HEADERS = {"User-Agent": f"DIS33-TourScraper/1.0 (TH Koeln student project; {CONTACT})"}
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


def fetch(title):
    """Return (html, meta). Download the article page only if it is not cached yet.

    robots.txt of Wikipedia disallows /w/ (and so /w/api.php) and /api/ for all
    user agents, but allows /wiki/<article>. So we fetch the article page itself."""
    html_path = HTML_DIR / f"{slug(title)}.html"
    meta_path = HTML_DIR / f"{slug(title)}.meta.json"
    if html_path.exists() and meta_path.exists():
        return html_path.read_text(encoding="utf-8"), json.loads(meta_path.read_text(encoding="utf-8"))
    url = BASE + quote(title.replace(" ", "_"), safe="")
    r = requests.get(url, headers=HEADERS, timeout=30)  # follows redirects
    r.raise_for_status()
    page = re.search(r'"wgPageName":"([^"]+)"', r.text)
    rev = re.search(r'"wgRevisionId":(\d+)', r.text)
    name = json.loads(f'"{page.group(1)}"') if page else title
    meta = {"title_requested": title, "title": name.replace("_", " "),
            "revid": int(rev.group(1)) if rev else None,
            "url": BASE + quote(name, safe=""),
            "downloaded_utc": datetime.now(timezone.utc).isoformat(timespec="seconds")}
    html_path.write_text(r.text, encoding="utf-8")
    meta_path.write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
    time.sleep(PAUSE)  # be polite
    return r.text, meta


def cell_text(cell):
    for sup in cell.select("sup.reference, sup.noprint, span.mw-ref, style, .sortkey, [style*='display:none']"):
        sup.decompose()
    for br in cell.find_all("br"):
        br.replace_with(" ")
    return re.sub(r"\s+", " ", cell.get_text(" ")).strip()


def expand(table):
    """Turn an HTML table into a grid, resolving rowspan/colspan.
    Returns header (list), rows (list of lists) and copied (list of sets of col idx)."""
    grid, copied, pending = [], [], {}  # pending[col] = [text, rows_left]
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
    TABLE_DIR.mkdir(parents=True, exist_ok=True)
    HTML_DIR.mkdir(parents=True, exist_ok=True)
    prov = []
    for artist, titles in PAGES.items():
        if artists and artist not in artists:
            continue
        for title in titles:
            try:
                html, meta = fetch(title)
            except Exception as e:  # page missing or renamed: log and go on
                print(f"SKIP {artist} / {title}: {e}")
                prov.append({"artist": artist, "title_requested": title, "error": str(e)})
                continue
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
            prov.append({"artist": artist, **meta, "concert_tables": n})
    prov_file = RAW / "provenance.csv"
    old = pd.read_csv(prov_file) if prov_file.exists() else pd.DataFrame()
    new = pd.DataFrame(prov)
    if not old.empty:
        old = old[~old["title_requested"].isin(new["title_requested"])]
    pd.concat([old, new], ignore_index=True).to_csv(prov_file, index=False)
    print(f"\nDone. Tables in {TABLE_DIR}, provenance in {RAW / 'provenance.csv'}")


if __name__ == "__main__":
    import sys
    main(sys.argv[1:] or None)
