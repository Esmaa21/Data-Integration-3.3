"""Clean table B (Wikimedia Pageviews) - Lab 7, Task 8.

Run from the project folder:   python src/clean_pageviews.py

Reads  data/raw/pageviews/*.json   (from src/get_pageviews.py, never changed)
Writes data/processed/wikimedia_pageviews.csv   month, artist, pageviews (+ flags)
       data/processed/pageviews_cleaning_log.csv
"""
import json
import re
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw" / "pageviews"
OUT = ROOT / "data" / "processed"
ARTISTS = {"Taylor_Swift": "Taylor Swift", "Ed_Sheeran": "Ed Sheeran", "Elton_John": "Elton John",
           "Bruce_Springsteen": "Bruce Springsteen", "Lady_Gaga": "Lady Gaga"}
MONTHS = pd.period_range("2017-01", "2026-01", freq="M").strftime("%Y-%m")
LOG = []


def log(step, df, note=""):
    LOG.append({"step": step, "rows": len(df), "note": note})
    print(f"{step:<42} {len(df):>5} rows  {note}")


def read_raw():
    rows = []
    for f in sorted(RAW.glob("*.json")):
        article, agent = f.stem.split("__")
        for item in json.loads(f.read_text(encoding="utf-8"))["items"]:
            rows.append({"article": item["article"], "agent": agent,
                         "timestamp": item["timestamp"], "views": item["views"]})
    raw = pd.DataFrame(rows)
    log("read raw JSON", raw, f"{raw['article'].nunique()} articles, agents {sorted(raw['agent'].unique())}")
    return raw


def clean(raw):
    df = raw.copy()
    df["month"] = df["timestamp"].str[:4] + "-" + df["timestamp"].str[4:6]
    df["artist"] = df["article"].map(ARTISTS)
    log("month from timestamp, artist from article", df, f"{df['artist'].isna().sum()} unknown articles")
    wide = df.pivot_table(index=["month", "artist"], columns="agent", values="views", aggfunc="sum").reset_index()
    wide = wide.rename(columns={"user": "pageviews", "all-agents": "pageviews_all_agents"})
    log("one row per month and artist", wide)
    # completeness: every artist in every month; a missing month stays missing (NaN), never 0
    full = pd.MultiIndex.from_product([MONTHS, sorted(ARTISTS.values())], names=["month", "artist"])
    wide = wide.set_index(["month", "artist"]).reindex(full).reset_index()
    wide["missing"] = wide["pageviews"].isna()
    log("reindex to all months x artists", wide, f"{wide['missing'].sum()} months without data (kept as NaN)")
    # flag (not drop) unusual months: more than 3x the artist's median
    med = wide.groupby("artist")["pageviews"].transform("median")
    wide["spike"] = wide["pageviews"] > 3 * med
    log("flag spikes (> 3x artist median)", wide, f"{wide['spike'].sum()} spike months")
    wide["pageviews"] = wide["pageviews"].astype("Int64")
    wide["pageviews_all_agents"] = wide["pageviews_all_agents"].astype("Int64")
    return wide[["month", "artist", "pageviews", "pageviews_all_agents", "missing", "spike"]]


def check(b):
    assert not b.duplicated(["month", "artist"]).any(), "key: month + artist is unique"
    assert b["month"].str.fullmatch(r"20\d{2}-(0[1-9]|1[0-2])").all(), "month is YYYY-MM"
    assert set(b["artist"]) == set(ARTISTS.values()), "exactly our five artists"
    assert (b.groupby("artist").size() == len(MONTHS)).all(), "109 months (01/2017-01/2026) per artist"
    assert (b["pageviews"].dropna() > 0).all(), "views are positive; missing stays NaN, never 0"
    both = b.dropna(subset=["pageviews", "pageviews_all_agents"])
    assert (both["pageviews"] <= both["pageviews_all_agents"]).all(), "user views <= all-agents views"
    assert (b["pageviews"].dropna() < 5_000_000).all(), "no month above 5 million views (German article)"
    assert not b["missing"].any(), f"no missing months: {b.loc[b['missing'], ['month', 'artist']].values.tolist()}"
    print("all rules passed")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    b = clean(read_raw())
    check(b)
    b.to_csv(OUT / "wikimedia_pageviews.csv", index=False)
    log("write wikimedia_pageviews.csv", b)
    pd.DataFrame(LOG).to_csv(OUT / "pageviews_cleaning_log.csv", index=False)


if __name__ == "__main__":
    main()
