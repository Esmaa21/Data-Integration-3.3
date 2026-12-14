"""Clean Destatis consumer price index for cultural services (61111-0004, CC13-09421).

Reads  data/raw/61111-0004_de_flat.zip (from src/get_destatis_kultur.sh, never edited)
Writes data/processed/destatis_kulturpreise.csv
       data/processed/destatis_cleaning_log.csv

Source: Statistisches Bundesamt (Destatis), GENESIS-Online, table 61111-0004
Licence: Datenlizenz Deutschland – Namensnennung – Version 2.0 (dl-de/by-2-0)
"""

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw" / "61111-0004_de_flat.zip"
OUT = ROOT / "data" / "processed"

TARGET = "CC13-09421"

LOG = []


def log(step, df, note=""):
    LOG.append({"step": step, "rows": len(df), "note": note})
    print(f"{step:<42} {len(df):>5} rows  {note}")


def read_raw():
    # ffcsv from get_destatis_kultur.sh: one row per month and value, decimal comma; pandas reads the ZIP directly
    raw = pd.read_csv(RAW, sep=";", dtype=str)
    log("read Destatis ffcsv", raw, f"series {TARGET}")
    return raw


def clean(raw):
    # keep only the index rows (2020=100); like 61111-0002, the flat file may also hold % change rows
    idx = raw[raw["value_unit"].str.strip() == "2020=100"]
    log("index rows only (2020=100)", idx, f"{len(raw) - len(idx)} other rows dropped")

    # key month as YYYY-MM: year from "time" + month number from "MONAT04"
    df = pd.DataFrame({
        "month": idx["time"].str.strip() + "-" + idx["1_variable_attribute_code"].str.strip().str[-2:],
        # "95,8" -> 95.8; errors="raise": a sign like "-" stops here instead of silently becoming NaN
        "kultur_index": pd.to_numeric(idx["value"].str.strip().str.replace(",", ".", regex=False), errors="raise"),
    })
    df = df.sort_values("month").reset_index(drop=True)
    log("month + kultur_index, sorted by month", df)
    return df


def check(df):
    assert not df.duplicated(["month"]).any(), "month must be unique"
    assert df["month"].str.fullmatch(r"20\d{2}-(0[1-9]|1[0-2])").all(), "month must be YYYY-MM"
    assert df["kultur_index"].notna().all(), "kultur_index must not be missing"
    assert (df["kultur_index"] > 0).all(), "kultur_index must be positive"
    assert len(df) == 108, f"expected 108 months, found {len(df)}"
    assert df["month"].min() == "2017-01", "unexpected start month"
    assert df["month"].max() == "2025-12", "unexpected end month"
    print("all rules passed")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    raw = read_raw()
    df = clean(raw)
    check(df)

    df.to_csv(OUT / "destatis_kulturpreise.csv", index=False)
    log("write destatis_kulturpreise.csv", df)

    pd.DataFrame(LOG).to_csv(OUT / "destatis_cleaning_log.csv", index=False)


if __name__ == "__main__":
    main()
