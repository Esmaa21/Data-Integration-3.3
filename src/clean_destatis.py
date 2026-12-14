"""Clean Destatis consumer price index data for cultural services.

Reads  data/destatis_kulturpreise.csv
Writes data/processed/destatis_kulturpreise.csv
       data/processed/destatis_cleaning_log.csv
"""

import csv
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "destatis_kulturpreise.csv"
OUT = ROOT / "data" / "processed"

TARGET = "CC13-09421"

MONTHS = {
    "Januar": "01",
    "Februar": "02",
    "März": "03",
    "April": "04",
    "Mai": "05",
    "Juni": "06",
    "Juli": "07",
    "August": "08",
    "September": "09",
    "Oktober": "10",
    "November": "11",
    "Dezember": "12",
}

LOG = []


def log(step, df, note=""):
    LOG.append({"step": step, "rows": len(df), "note": note})
    print(f"{step:<42} {len(df):>5} rows  {note}")


def read_raw():
    with open(RAW, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.reader(f, delimiter=";"))

    matches = [row for row in rows if row and row[0].strip() == TARGET]
    if len(matches) != 1:
        raise ValueError(f"Expected exactly one row for {TARGET}, found {len(matches)}")

    log("read Destatis CSV", pd.DataFrame(matches), f"category {TARGET}")
    return rows, matches[0]


def clean(rows, target):
    years = rows[7][2:]
    months = rows[8][2:]
    values = target[2:]

    if len(years) != len(months) or len(years) != len(values):
        raise ValueError("Year, month and value columns do not have matching lengths")

    records = []
    for i in range(0, len(values), 2):
        year = years[i].strip()
        month = months[i].strip()
        index_value = values[i].strip()
        quality = values[i + 1].strip() if i + 1 < len(values) else ""

        if month not in MONTHS:
            raise ValueError(f"Unknown month: {month}")

        records.append({
            "month": f"{year}-{MONTHS[month]}",
            "index": index_value,
            "quality_flag": quality or pd.NA,
        })

    df = pd.DataFrame(records)
    log("extract target category and monthly values", df)

    df["index"] = pd.to_numeric(
        df["index"].str.replace(",", ".", regex=False),
        errors="coerce",
    )
    df["quality_flag"] = df["quality_flag"].replace("", pd.NA)
    log("convert index values to numeric", df,
        f"{df['index'].isna().sum()} missing index values")

    return df


def check(df):
    assert not df.duplicated(["month"]).any(), "month must be unique"
    assert df["month"].str.fullmatch(r"20\d{2}-(0[1-9]|1[0-2])").all(), "month must be YYYY-MM"
    assert df["index"].notna().all(), "index values must not be missing"
    assert (df["index"] > 0).all(), "index values must be positive"
    assert len(df) == 108, f"expected 108 months, found {len(df)}"
    assert df["month"].min() == "2017-01", "unexpected start month"
    assert df["month"].max() == "2025-12", "unexpected end month"
    print("all rules passed")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    rows, target = read_raw()
    df = clean(rows, target)
    check(df)

    df.to_csv(OUT / "destatis_kulturpreise.csv", index=False)
    log("write destatis_kulturpreise.csv", df)

    pd.DataFrame(LOG).to_csv(OUT / "destatis_cleaning_log.csv", index=False)


if __name__ == "__main__":
    main()
