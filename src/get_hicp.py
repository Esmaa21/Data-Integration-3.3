"""HICP Germany from Eurostat (dataset prc_hicp_midx, index 2015 = 100).

Downloads two series as JSON-stat into data/raw/hicp/ and writes
data/processed/hicp.csv with one row per month:

    month, hicp_kultur (CP09421 cinemas, theatres, concerts), hicp_gesamt (CP00 all items),
    hicp_kultur_low_reliability (Eurostat status flag "u")

Eurostat API: free, no key. Licence: Eurostat re-use policy (CC BY 4.0).
"""
import json
from pathlib import Path

import pandas as pd
import requests

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw" / "hicp"
OUT = ROOT / "data" / "processed"
URL = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/prc_hicp_midx"
SERIES = {"CP09421": "hicp_kultur", "CP00": "hicp_gesamt"}
START, END = "2017-01", "2026-01"


def download(coicop):
    params = {"geo": "DE", "coicop": coicop, "unit": "I15", "sinceTimePeriod": START}
    r = requests.get(URL, params=params, timeout=60)
    r.raise_for_status()
    RAW.mkdir(parents=True, exist_ok=True)
    (RAW / f"prc_hicp_midx_DE_{coicop}.json").write_text(r.text, encoding="utf-8")
    return r.json()


def parse(js, name):
    """JSON-stat 2.0: values and status are keyed by the position on the time axis."""
    index = js["dimension"]["time"]["category"]["index"]
    rows = []
    for month, pos in index.items():
        value = js["value"].get(str(pos))
        status = js.get("status", {}).get(str(pos), "")
        rows.append({"month": month, name: value, f"{name}_low_reliability": status == "u"})
    return pd.DataFrame(rows)


def main(offline=False):
    tables = []
    for coicop, name in SERIES.items():
        file = RAW / f"prc_hicp_midx_DE_{coicop}.json"
        js = json.loads(file.read_text(encoding="utf-8")) if offline else download(coicop)
        tables.append(parse(js, name))
    hicp = tables[0].merge(tables[1], on="month", how="outer", validate="one_to_one")
    hicp = hicp[(hicp["month"] >= START) & (hicp["month"] <= END)]
    hicp = hicp.drop(columns="hicp_gesamt_low_reliability").sort_values("month")
    hicp = hicp.rename(columns={"hicp_kultur_low_reliability": "hicp_low_reliability"})
    OUT.mkdir(parents=True, exist_ok=True)
    hicp.to_csv(OUT / "hicp.csv", index=False)
    print(f"hicp.csv: {len(hicp)} months, {hicp['month'].min()} to {hicp['month'].max()}, "
          f"{hicp['hicp_low_reliability'].sum()} months flagged low reliability")
    return hicp


if __name__ == "__main__":
    main()
