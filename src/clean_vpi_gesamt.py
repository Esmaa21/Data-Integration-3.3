"""Bereinigung VPI gesamt (Destatis 61111-0002): data/raw -> data/processed."""
from pathlib import Path

import pandas as pd

RAW = Path("data/raw/61111-0002_de_flat.zip")   # wie heruntergeladen, nie bearbeitet
OUT = Path("data/processed/vpi_gesamt.csv")

def clean_vpi(raw: pd.DataFrame):
    log = []

    def keep(df, why):
        # Schritt und Zeilenzahl ins Log schreiben
        log.append(f"{why:<40}{len(df):>6,}")
        return df

    t = keep(raw, "Rohdaten (alle Zeilen)")
    # Nur den Index behalten; die beiden %-Zeilen pro Monat tragen dieselbe
    # Beschriftung ("in") und sind in der Flat-Datei nicht zu unterscheiden
    t = keep(t[t["value_unit"] == "2020=100"], "nur Indexzeilen (2020=100)")
    # "116,6" -> 116.6; errors="raise": ein Zeichen wie "-" würde hier stoppen, statt still NaN zu werden
    t = t.assign(vpi_gesamt=pd.to_numeric(t["value"].str.replace(",", "."), errors="raise"))
    # Schlüssel month im Format JJJJ-MM: Jahr + Monatsnummer aus "MONAT04"
    t = t.assign(month=t["time"].astype(str) + "-" + t["1_variable_attribute_code"].str[-2:])
    t = keep(t[["month", "vpi_gesamt"]].sort_values("month").reset_index(drop=True),
             "Spalten month, vpi_gesamt; chronologisch sortiert (Jahr, Monat)")
    return t, log

def check_vpi(vpi: pd.DataFrame, raw: pd.DataFrame) -> pd.DataFrame:
    
    # Regel 1 - Schlüssel: jeder Monat genau einmal, Format JJJJ-MM
    assert vpi["month"].is_unique, "Regel 1: month ist nicht eindeutig"
    assert vpi["month"].str.fullmatch(r"\d{4}-(0[1-9]|1[0-2])").all(), "Regel 1: month nicht im Format JJJJ-MM"
    
    # Regel 2 - Vollständigkeit: genau 108 Monate, 2017-01 bis 2025-12, ohne Lücken
    months = pd.period_range("2017-01", "2025-12", freq="M").strftime("%Y-%m").tolist()
    assert vpi["month"].tolist() == months, "Regel 2: nicht genau die Monate 2017-01 bis 2025-12"
    
    # Regel 3 - fehlende Werte: keine NaN; "-" (nichts vorhanden) nur in %-Zeilen
    assert vpi["vpi_gesamt"].notna().all(), "Regel 3: vpi_gesamt hat fehlende Werte"
    assert (raw.loc[raw["value"] == "-", "value_unit"] == "%").all(), "Regel 3: '-' in einer Indexzeile"
    
    # Regel 4 - Bereich
    assert vpi["vpi_gesamt"].between(90, 130).all(), "Regel 4: vpi_gesamt außerhalb von 90 bis 130"
    
    # Regel 5 - Basis 2020 = 100
    mean_2020 = vpi.loc[vpi["month"].str.startswith("2020"), "vpi_gesamt"].mean()
    assert round(mean_2020, 1) == 100.0, f"Regel 5: Mittelwert 2020 ist {mean_2020:.2f}, nicht 100"
    
    # Regel 6 - Spaltenvergleich: Veränderung zum Vorjahresmonat, aus dem Index berechnet, stimmt bis auf 0,1
    # mit einer der beiden %-Angaben von Destatis überein. Toleranz 0,1, weil Destatis den Index auf eine
    # Nachkommastelle gerundet veröffentlicht, die Veränderung aber aus ungerundeten Werten berechnet
    # (Regel schlug ohne Toleranz bei 2022-04 an: 6,2 berechnet, 6,3 bei Destatis). "-" = 0 (Zeichenerklärung -> "nichts vorhanden")
    pct = raw[raw["value_unit"] == "%"]
    pct = pct.assign(month=pct["time"].astype(str) + "-" + pct["1_variable_attribute_code"].str[-2:],
                     p=pd.to_numeric(pct["value"].replace("-", "0").str.replace(",", ".")))
    destatis = pct.groupby("month")["p"].apply(list)
    yoy = (vpi["vpi_gesamt"] / vpi["vpi_gesamt"].shift(12) * 100 - 100).round(1)
    bad = [(m, y, destatis[m]) for m, y in zip(vpi["month"], yoy)
           if pd.notna(y) and not any(abs(p - y) <= 0.1 + 1e-9 for p in destatis[m])]
    assert not bad, f"Regel 6: berechnete Vorjahresveränderung passt nicht zu Destatis: {bad}"
    
    # Regel 7 - Einheit: alle Indexzeilen der Rohdaten wurden übernommen
    assert (raw["value_unit"] == "2020=100").sum() == len(vpi), "Regel 7: Zahl der Indexzeilen stimmt nicht"
    return vpi

def main():
    # Dezimalkomma; Codes als Text, nicht als Zahl
    raw = pd.read_csv(RAW, sep=";", decimal=",", dtype={"statistics_code": str})
    vpi, log = clean_vpi(raw)
    check_vpi(vpi, raw)           # Regeln vor dem Schreiben prüfen
    OUT.parent.mkdir(parents=True, exist_ok=True)
    vpi.to_csv(OUT, index=False)
    print("\n".join(log))
    print("Alle 7 Regeln bestanden.")
    print(f"{len(raw)} Zeilen gelesen, {len(vpi)} geschrieben nach {OUT}")

if __name__ == "__main__":
    main()