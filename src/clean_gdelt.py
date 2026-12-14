"""Bereinigung von Quelle C: GDELT-Artikel pro Monat und Künstler (Lab 7, Task 8).

Liest   data/gdelt_articles.csv            (Ausgangsdatei, wird nie verändert)
Schreibt data/processed/gdelt_articles.csv  (bereinigte Tabelle)
         data/processed/gdelt_cleaning_log.csv (Zeilen nach jedem Schritt)

Aufruf aus dem Hauptordner des Repos:  python src/clean_gdelt.py

Zur Ausgangsdatei: Sie ist das Ergebnis von data/gdelt_articles.sql (BigQuery, 09.11.2026,
282,47 GB). BigQuery lieferte 527 Zeilen; Monate ohne Treffer fehlten und wurden damals per
Python als 0 ergänzt (545 Zeilen). Der unbearbeitete Export liegt nicht mehr vor, und ein neuer
Abruf kostet 282 GB des BigQuery-Kontingents. Deshalb bleibt die Datei als einzige Kopie in Git
und wird hier nur gelesen.
"""

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "data" / "gdelt_articles.csv"
PROC = ROOT / "data" / "processed"
OUT = PROC / "gdelt_articles.csv"
LOG = PROC / "gdelt_cleaning_log.csv"

START, END = "2017-01", "2025-12"  # Gruppenentscheidung 14.12.2026: Zeitraum 01/2017 bis 12/2025
ARTISTS = ["Bruce Springsteen", "Ed Sheeran", "Elton John", "Lady Gaga", "Taylor Swift"]
OUTAGE_MONTHS = ["2025-06"]  # GDELT-Ausfall ca. 14.06.-01.07.2025 (siehe gdelt_articles.sql)
ROWS_FROM_BIGQUERY = 527  # laut gdelt_articles.sql: Zeilen mit mindestens einem Treffer

log = []


def step(name, df, note=""):
    log.append({"step": len(log) + 1, "description": name, "rows": len(df), "note": note})
    print(f"{len(log)}. {name}: {len(df)} Zeilen {note}".rstrip())
    return df


def check_gdelt(df, months, expected_hits):
    """Gültigkeitsregeln für die bereinigte Tabelle. Jede Regel ist ein assert mit Meldung."""
    # 1 Schlüssel: month + artist eindeutig
    dup = df.duplicated(["month", "artist"]).sum()
    assert dup == 0, f"Regel 1: {dup} doppelte Schlüssel month + artist"
    # 2 month im Format JJJJ-MM und im Zeitraum
    bad = df.loc[~df["month"].str.fullmatch(r"\d{4}-(0[1-9]|1[0-2])"), "month"].tolist()
    assert not bad, f"Regel 2: Monate nicht im Format JJJJ-MM: {bad[:5]}"
    assert df["month"].between(START, END).all(), "Regel 2: Monat außerhalb des Zeitraums"
    # 3 genau unsere fünf Künstler, jeder mit allen Monaten (vollständiges Raster)
    assert sorted(df["artist"].unique()) == ARTISTS, f"Regel 3: Künstler {sorted(df['artist'].unique())}"
    per_artist = df.groupby("artist")["month"].nunique()
    assert (per_artist == len(months)).all(), f"Regel 3: Monate pro Künstler {per_artist.to_dict()}"
    # 4 article_count ist eine ganze Zahl >= 0 und fehlt nie
    assert df["article_count"].notna().all(), "Regel 4: article_count fehlt"
    assert (df["article_count"] >= 0).all(), "Regel 4: negative article_count"
    # 5 avg_tone liegt auf der GDELT-Skala von -100 bis +100
    tone = df["avg_tone"].dropna()
    assert tone.between(-100, 100).all(), "Regel 5: avg_tone außerhalb von -100 bis +100"
    # 6 vergleicht zwei Spalten: avg_tone fehlt genau dann, wenn es keinen Artikel gibt
    mismatch = (df["avg_tone"].isna() != (df["article_count"] == 0)).sum()
    assert mismatch == 0, f"Regel 6: {mismatch} Zeilen, in denen avg_tone und article_count nicht zusammenpassen"
    # 7 Abgleich mit der Quelle: so viele Zeilen mit Treffern wie BigQuery im Zeitraum geliefert hat
    hits = int((df["article_count"] > 0).sum())
    assert hits == expected_hits, f"Regel 7: {hits} Zeilen mit Treffern, erwartet {expected_hits}"
    # 8 Der Ausfallmonat ist markiert, kein anderer
    flagged = sorted(df.loc[df["gdelt_outage"], "month"].unique())
    assert flagged == OUTAGE_MONTHS, f"Regel 8: markierte Ausfallmonate {flagged}"


def main():
    PROC.mkdir(parents=True, exist_ok=True)
    months = pd.period_range(START, END, freq="M").strftime("%Y-%m").tolist()

    raw = pd.read_csv(SOURCE, dtype={"month": "string", "artist": "string"})
    df = step("Ausgangsdatei gelesen", raw.copy())
    raw_hits = int((raw["article_count"] > 0).sum())
    assert raw_hits == ROWS_FROM_BIGQUERY, f"Quelle: {raw_hits} Zeilen mit Treffern statt {ROWS_FROM_BIGQUERY} laut SQL-Datei"
    expected_hits = int(((raw["article_count"] > 0) & raw["month"].between(START, END)).sum())

    df["month"] = df["month"].str.strip()
    df["artist"] = df["artist"].str.strip()
    df["article_count"] = pd.to_numeric(df["article_count"], errors="raise").astype("Int64")
    df["avg_tone"] = pd.to_numeric(df["avg_tone"], errors="raise").astype("Float64")
    df = step("Leerzeichen entfernt, Typen gesetzt (article_count Int64, avg_tone Float64)", df)

    before = len(df)
    df = df[df["month"].between(START, END)]
    df = step(f"Zeitraum {START} bis {END}", df, f"({before - len(df)} entfernt)")

    before = len(df)
    df = df.drop_duplicates(["month", "artist"])
    df = step("Duplikate auf month + artist entfernt", df, f"({before - len(df)} entfernt)")

    grid = pd.MultiIndex.from_product([months, ARTISTS], names=["month", "artist"]).to_frame(index=False)
    grid = grid.astype({"month": "string", "artist": "string"})
    before = len(df)
    df = grid.merge(df, on=["month", "artist"], how="left", validate="one_to_one")
    added = len(df) - before
    df = step("Raster 5 Künstler x alle Monate (fehlende Monate bleiben leer, nicht 0)", df, f"({added} ergänzt)")

    df["no_articles"] = df["article_count"] == 0
    df["gdelt_outage"] = df["month"].isin(OUTAGE_MONTHS)
    df = step("Markiert: no_articles (0 Artikel, avg_tone leer), gdelt_outage (Ausfall Juni 2025)", df,
              f"({int(df['no_articles'].sum())} bzw. {int(df['gdelt_outage'].sum())} Zeilen)")

    df = df.sort_values(["artist", "month"]).reset_index(drop=True)
    check_gdelt(df, months, expected_hits)
    print("Alle 8 Regeln bestanden.")

    # Zeigen, dass eine Regel scheitern kann: ein doppelter Schlüssel muss Regel 1 auslösen.
    broken = pd.concat([df, df.head(1)], ignore_index=True)
    try:
        check_gdelt(broken, months, expected_hits)
    except AssertionError as err:
        print(f"Test: Regel greift wie erwartet bei kaputten Daten -> {err}")
    else:
        raise RuntimeError("Regel 1 hat einen doppelten Schlüssel nicht erkannt")

    df.to_csv(OUT, index=False)
    pd.DataFrame(log).to_csv(LOG, index=False)
    print(f"Geschrieben: {OUT.relative_to(ROOT)} {df.shape}, {LOG.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
