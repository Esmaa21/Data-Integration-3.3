
"""Clean Destatis table 61111-0004.

Reads the original Destatis CSV without modifying it.
Extracts CC13-09421 (cinemas, theatres, concerts, circus).
Writes one row per month to data/processed/.
"""

import csv
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "destatis_kulturpreise.csv"
OUT = ROOT / "data" / "processed"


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


def read_raw():
    """Read the original CSV with its multi-row header."""
    with open(RAW, encoding="utf-8-sig", newline="") as file:
        rows = list(csv.reader(file, delimiter=";"))

    return rows


def clean(rows):
    """Extract the requested Destatis category."""
    years = rows[7]
    months = rows[8]

    target = next(
        row for row in rows
        if row and row[0].strip() == "CC13-09421"
    )

    result = []

    for col in range(2, len(years), 2):
        year = years[col].strip()
        month_name = months[col].strip()

        if not year or not month_name:
            continue

        month = f"{year}-{MONTHS[month_name]}"
        value = target[col].strip()
        status = target[col + 1].strip()

        result.append({
            "month": month,
            "destatis_kulturpreise": (
                float(value.replace(",", "."))
                if value else None
            ),
            "destatis_status": status or None,
        })

    df = pd.DataFrame(result)
    df = df.sort_values("month").reset_index(drop=True)

    return df


def check(df):
    """Check the processed data."""
    assert df["month"].is_unique, "Duplicate months found"
    assert df["month"].is_monotonic_increasing
    assert len(df) == 108, f"Expected 108 months, got {len(df)}"
    assert df["destatis_kulturpreise"].notna().all()
    assert df["month"].iloc[0] == "2017-01"
    assert df["month"].iloc[-1] == "2025-12"


def main():
    rows = read_raw()
    df = clean(rows)
    check(df)

    OUT.mkdir(parents=True, exist_ok=True)
    output = OUT / "destatis_kulturpreise.csv"
    df.to_csv(output, index=False)

    print(f"Saved {output}")
    print(f"Rows: {len(df)}")
    print(df.head())


if __name__ == "__main__":
    main()
