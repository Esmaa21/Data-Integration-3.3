"""Clean the scraped Wikipedia tour tables (Lab 7, Task 8).

Run from the project folder:   python src/clean_tours.py

Reads  data/raw/tables/*.csv   (written by src/scrape_tours.py, never changed)
Writes data/processed/shows.csv          one row per show (played or cancelled)
       data/processed/engagements.csv    one row per attendance figure (a venue run of 1+ nights)
       data/processed/shows_monthly.csv  one row per artist and month (join key for other sources)
       data/processed/cleaning_log.csv   number of rows after every step

Nothing is edited by hand. Missing values stay missing (NaN) and are flagged, never set to 0.
"""
import re
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw" / "tables"
OUT = ROOT / "data" / "processed"
PERIOD = ("2017-01-01", "2025-12-31")  # our project period, 01/2017-12/2025

# Shows per tour, counted by hand on the Wikipedia pages on 11.12.2026
# (rows of the concert tables without 'Total' rows). If a page changes, update these.
EXPECTED_SHOWS = {
    ("Reputation Stadium Tour", "played"): 53,
    ("The Eras Tour", "played"): 149,
    ("The Eras Tour", "cancelled"): 3,
    ("Springsteen and E Street Band 2023–2025 Tour", "played"): 130,
    ("Springsteen and E Street Band 2023–2025 Tour", "cancelled"): 33,

    # Ed Sheeran: rows of the concert tables on the Wikipedia pages (11.12.2026),
    # without the 'Total' rows, ÷ Tour: 113+94+54-1=260; +−=÷× Tour: 52+40+41+50-1=182
    ("÷ Tour", "played"): 260,
    ("÷ Tour", "cancelled"): 7,
    ("+−=÷× Tour", "played"): 182,
    ("+−=÷× Tour", "cancelled"): 2,

    # Lady Gaga: rows of the concert tables on the Wikipedia pages (14.12.2026), without the
    # 'Total' rows. Joanne: 50-1=49 (+11 cancelled); Chromatica Ball: 21-1=20. "The Mayhem Ball"
    # now redirects to "The Art of Personal Chaos": 9 promotional shows + 86 tour shows, of which
    # 56 lie in our period up to 12/2025 -> 65 (6 more follow in 01/2026); its one cancelled
    # show (April 2026) lies after it.
    ("Joanne World Tour", "played"): 49,
    ("Joanne World Tour", "cancelled"): 11,
    ("The Chromatica Ball", "played"): 20,
    ("The Art of Personal Chaos", "played"): 65,

    # Elton John: rows of the concert tables on the Wikipedia page (15.12.2026), without the
    # 'Total' row. Farewell Yellow Brick Road: 42+112+25+93+(59-1)=330; cancelled table: 12.
    ("Farewell Yellow Brick Road", "played"): 330,
    ("Farewell Yellow Brick Road", "cancelled"): 12,
}

# The 'Total' row of The Art of Personal Chaos (The Mayhem Ball) counts the tour from 16.07.2025.
# The promotional shows before it (Coachella, Mexico City, Copacabana Beach, ...) are in their
# own table on the page and not in that total.
TOTAL_FROM = {"The Art of Personal Chaos": "2025-07-16"}

# Elton John: the rows of the Farewell Yellow Brick Road tables add up to 6,014,058 people,
# 19,248 (0.3 %) more than the page's 'Total' row (5,994,810). No row is counted twice
# (checked 15.12.2026); the revenue rows are also 0.1 % above the page total, so the 'Total'
# row itself is slightly out of date. Allowed difference for this page: 0.5 %.
TOTAL_TOLERANCE = {"Farewell Yellow Brick Road": 0.005}

LOG = []


def log(step, df, note=""):
    LOG.append({"step": step, "rows": len(df), "note": note})
    print(f"{step:<45} {len(df):>6} rows  {note}")


# ---------------------------------------------------------------- 1 read
def read_raw():
    frames = []
    for f in sorted(RAW.glob("*.csv")):
        df = pd.read_csv(f, dtype=str, keep_default_na=False)
        date_col = next(c for c in df.columns if c.lower().startswith("date"))
        m = re.search(r"(\d{4})", date_col)
        df["_header_year"] = m.group(1) if m else ""
        df["_file"] = f.name
        # read as text, so the row and table numbers must become numbers again:
        # sorted as text, row "10" would come before row "2"
        df["_row"] = df["_row"].astype(int)
        df["_table"] = df["_table"].astype(int)
        frames.append(standardise(df))
    raw = pd.concat(frames, ignore_index=True)
    log("read raw tables", raw, f"{len(frames)} files")
    return raw


def standardise(df):
    """Map the different header spellings to one set of names."""
    mapping = {}
    for c in df.columns:
        lc = c.lower()
        if c.startswith("_"):
            continue
        if lc.startswith("date"):
            mapping[c] = "date_text"
        elif lc.startswith("city"):
            mapping[c] = "city"
        elif lc.startswith("country"):
            mapping[c] = "country"
        elif lc.startswith("venue"):
            mapping[c] = "venue"
        elif lc.startswith("opening"):
            mapping[c] = "opening_acts"
        elif "attendance" in lc or "tickets" in lc:
            mapping[c] = "attendance_text"
        elif "revenue" in lc or "gross" in lc:
            mapping[c] = "revenue_text"
        elif lc.startswith("reason") or lc.startswith("cause"):
            mapping[c] = "cancel_reason"
    copied = df["_rowspan_copied"].str.split(";")
    df = df.rename(columns=mapping)
    # which standard columns were copied down from a merged cell above?
    df["_att_copied"] = copied.apply(lambda cs: any(mapping.get(c) == "attendance_text" for c in cs))
    df["_rev_copied"] = copied.apply(lambda cs: any(mapping.get(c) == "revenue_text" for c in cs))
    keep = ["_artist", "_page", "_table", "_kind", "_row", "_header_year", "_file", "_att_copied", "_rev_copied",
            "date_text", "city", "country", "venue", "opening_acts", "attendance_text", "revenue_text", "cancel_reason"]
    for k in keep:
        if k not in df.columns:
            df[k] = pd.NA
    return df[keep]


# ---------------------------------------------------------------- 2 drop non-show rows
def split_rows(raw):
    is_total = raw["date_text"].str.strip().str.lower().eq("total")
    totals = raw[is_total].copy()
    df = raw[~is_total]
    log("drop 'Total' rows", df, f"{is_total.sum()} total rows kept aside for a check")
    # a section row (e.g. 'North America') repeats the same text in every column
    same = df[["date_text", "city", "venue"]].nunique(axis=1).eq(1) & df["date_text"].eq(df["venue"])
    df = df[~same]
    log("drop section rows (leg headings)", df, f"{same.sum()} rows")
    return df.copy(), totals


# ---------------------------------------------------------------- 3 parse values
MONTHS = "January|February|March|April|May|June|July|August|September|October|November|December"


def parse_date(text, header_year):
    """'March 17', '4 July', 'March 17, 2023' -> Timestamp. Year from the cell or the header."""
    t = re.sub(r"\[.*?\]", "", str(text)).strip()
    y = re.search(r"(?<!\d)(?:19|20)\d{2}(?!\d)", t)  # '2017o': footnote letters can stick to the year
    year = y.group(0) if y else header_year
    md = re.search(rf"({MONTHS})\s+(\d{{1,2}})|(\d{{1,2}})\s+({MONTHS})", t)
    if not md or not year:
        return pd.NaT
    month = md.group(1) or md.group(4)
    day = md.group(2) or md.group(3)
    return pd.to_datetime(f"{day} {month} {year}", format="%d %B %Y", errors="coerce")


def parse_attendance(text):
    """'140,000 / 140,000' -> (140000, 140000); '72,171' -> (72171, NaN); '—' -> (NaN, NaN)."""
    nums = [int(n.replace(",", "")) for n in re.findall(r"\d[\d,]*", re.sub(r"\(.*?\)", "", str(text)))]
    nums = [n for n in nums if n > 0]
    sold = nums[0] if nums else pd.NA
    cap = nums[1] if len(nums) > 1 else pd.NA
    return sold, cap


CURRENCIES = {"$": "USD", "£": "GBP", "€": "EUR", "¥": "JPY", "A$": "AUD", "C$": "CAD", "R$": "BRL"}


def parse_revenue(text):
    t = str(text)
    m = re.search(r"(A\$|C\$|R\$|US\$|\$|£|€|¥)\s*([\d,]+(?:\.\d+)?)\s*(million)?", t)
    if not m:
        return pd.NA, pd.NA
    value = float(m.group(2).replace(",", ""))
    if m.group(3):
        value *= 1_000_000
    sym = "$" if m.group(1) == "US$" else m.group(1)
    return value, CURRENCIES[sym]


def parse(df):
    df["date"] = [parse_date(t, y) for t, y in zip(df["date_text"], df["_header_year"])]
    att = df["attendance_text"].fillna("").apply(parse_attendance)
    df["attendance"] = pd.array([a[0] for a in att], dtype="Int64")
    df["capacity"] = pd.array([a[1] for a in att], dtype="Int64")
    rev = df["revenue_text"].fillna("").apply(parse_revenue)
    df["revenue"] = pd.array([r[0] for r in rev], dtype="Float64")
    df["currency"] = [r[1] for r in rev]
    df["status"] = df["_kind"].map({"shows": "played", "cancelled": "cancelled"})
    for c in ["city", "country", "venue", "opening_acts"]:
        # Wikipedia adds a link to another language version (e.g. "Eichenring [ de ]")
        # when there is no English article. Remove it, it is not part of the name.
        df[c] = df[c].str.replace(r"\s*\[\s*[a-z]{2,3}\s*\]", "", regex=True)
        df[c] = df[c].str.strip().replace({"": pd.NA, "—": pd.NA, "—N/a": pd.NA, "N/a": pd.NA})
    df = df.rename(columns={"_artist": "artist", "_page": "tour"})
    log("parse date, attendance, revenue", df, f"{df['date'].isna().sum()} dates not parsed")
    return df


# ---------------------------------------------------------------- 4 one figure per venue run
def engagements(df):
    """Wikipedia gives one attendance figure for a run of nights at one venue (merged cell).
    Keep the figure on the first night only and count the nights it covers."""
    df = df.sort_values(["artist", "tour", "_table", "_row"]).reset_index(drop=True)
    df["engagement_id"] = (~df["_att_copied"]).cumsum()
    nights = df.groupby("engagement_id")["date"].transform("size")
    df["shows_in_figure"] = nights.where(~df["_att_copied"])
    for c in ["attendance", "capacity"]:
        df.loc[df["_att_copied"], c] = pd.NA
    df.loc[df["_rev_copied"], ["revenue", "currency"]] = pd.NA
    # Found on the real data: the Eras Tour page gives the SAME figure (753,112) for both
    # Wembley runs (June and August 2024): it is the total of all 8 nights, not of each run.
    # So when one tour repeats a figure at the same venue, keep it once and count all nights.
    first = df[df["attendance"].notna()]
    dup = first.duplicated(["tour", "venue", "attendance"], keep="first")
    for _, g in first.groupby(["tour", "venue", "attendance"]):
        if len(g) > 1:
            ids = g["engagement_id"]
            df.loc[g.index[0], "shows_in_figure"] = df["engagement_id"].isin(ids).sum()
            df.loc[g.index[1:], ["attendance", "capacity", "shows_in_figure"]] = pd.NA
            df.loc[df["engagement_id"].isin(ids), "engagement_id"] = ids.iloc[0]
    log("same figure repeated at one venue: count once", df, f"{dup.sum()} repeated figures blanked")
    df["attendance_missing"] = df.groupby("engagement_id")["attendance"].transform(lambda s: s.isna().all())
    cancelled = df["status"] == "cancelled"
    df.loc[cancelled, "shows_in_figure"] = pd.NA
    df["attendance_missing"] = df["attendance_missing"].astype("boolean")
    df.loc[cancelled, "attendance_missing"] = pd.NA  # not applicable, not unknown
    log("attendance once per venue run", df, f"{df['_att_copied'].sum()} copied figures blanked")
    return df


# ---------------------------------------------------------------- 5 period + duplicates
def finish(df):
    df = df[df["date"].between(*PERIOD)]
    log("keep period 01/2017-12/2025", df)
    before = len(df)
    df = df.drop_duplicates(["artist", "date", "venue", "status"])
    log("drop duplicate shows", df, f"{before - len(df)} duplicates")
    df["month"] = df["date"].dt.strftime("%Y-%m")
    cols = ["artist", "tour", "date", "month", "city", "country", "venue", "opening_acts", "status",
            "cancel_reason", "attendance", "capacity", "shows_in_figure", "attendance_missing",
            "revenue", "currency", "engagement_id"]
    return df[cols].reset_index(drop=True)


# ---------------------------------------------------------------- 6 rules as code
def check(shows, totals):
    played = shows[shows["status"] == "played"]
    assert shows["date"].notna().all(), "every show has a parsed date"
    assert not played.duplicated(["artist", "date", "venue"]).any(), "key: artist + date + venue is unique"
    assert shows["date"].between(*PERIOD).all(), "all shows lie in 01/2017-12/2025"
    assert played["country"].notna().all(), "every played show has a country"
    assert played["venue"].notna().all(), "every played show has a venue"
    assert (played["attendance"].dropna() > 0).all(), "attendance is never 0: missing stays NaN"
    both = played.dropna(subset=["attendance", "capacity"])
    assert (both["attendance"] <= both["capacity"]).all(), "attendance <= capacity (compares two columns)"

    per_show = played["attendance"] / played["shows_in_figure"]
    # Known exception: Lady Gaga's free concert on Copacabana Beach (03.05.2025) had about
    # 2.5 million people. The figure is real, so it is kept and only exempt from the next rule.
    free = (played["tour"] == "The Art of Personal Chaos") & (played["date"] == "2025-05-03")

    # Diagnostic: show the records that break the next rule before it fails
    bad = played.loc[
        (per_show > 200_000) & ~free,
        ["tour", "date", "city", "venue", "attendance", "shows_in_figure"]
    ].copy()
    if len(bad):
        bad["attendance_per_show"] = per_show[bad.index]
        print("More than 200,000 people per show:")
        print(bad.to_string(index=False))

    assert (per_show[~free].dropna() <= 200_000).all(), "at most 200,000 people per show (free concerts excepted)"
    assert shows.loc[shows["status"] == "cancelled", "attendance"].isna().all(), "cancelled shows have no attendance"
    assert (shows["engagement_id"].groupby(shows["engagement_id"]).size() <= 10).all(), "a venue run has at most 10 nights"
    # the sum of a tour's figures must not exceed the 'Total' row on its page
    for _, t in totals.iterrows():
        total, _ = parse_attendance(t["attendance_text"])
        if pd.isna(total):
            continue
        in_total = played["tour"] == t["_page"]
        if t["_page"] in TOTAL_FROM:  # shows before the tour proper are not in the page total
            in_total &= played["date"] >= TOTAL_FROM[t["_page"]]
        s = played.loc[in_total, "attendance"].sum()
        assert s <= total * (1 + TOTAL_TOLERANCE.get(t["_page"], 0.001)), f"{t['_page']}: sum of attendance {s:,} exceeds the page total {total:,}"
        print(f"check {t['_page']}: sum {s:,} of page total {total:,} ({s / total:.1%})")
    counts = shows.groupby(["tour", "status"]).size()
    for key, n in EXPECTED_SHOWS.items():
        if key in counts.index or key[0] in shows["tour"].values:
            assert counts.get(key, 0) == n, f"{key}: {counts.get(key, 0)} shows, the page lists {n}"
    print("all rules passed")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    raw = read_raw()
    df, totals = split_rows(raw)
    df = engagements(parse(df))
    shows = finish(df)
    check(shows, totals)
    shows.to_csv(OUT / "shows.csv", index=False)
    eng = shows[shows["shows_in_figure"].notna()]
    eng.to_csv(OUT / "engagements.csv", index=False)
    monthly = (shows[shows["status"] == "played"]
               .groupby(["artist", "month"])
               .agg(shows=("date", "size"), countries=("country", "nunique"),
                    attendance=("attendance", lambda s: s.sum(min_count=1)), shows_germany=("country", lambda c: (c == "Germany").sum()))
               .reset_index())
    monthly.to_csv(OUT / "shows_monthly.csv", index=False)
    log("write shows.csv", shows)
    pd.DataFrame(LOG).to_csv(OUT / "cleaning_log.csv", index=False)


if __name__ == "__main__":
    main()
