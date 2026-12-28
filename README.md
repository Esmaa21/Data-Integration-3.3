# Data-Integration-3.3

**Datensatz:** [Zenodo](https://zenodo.org/records/25328176), DOI: [10.5281/zenodo.25328176](https://doi.org/10.5281/zenodo.25328176) (Version 1.0, CC BY-SA 4.0)

**Projektfrage in einem Satz:** Hängen Online-Aufmerksamkeit (Wikipedia-Aufrufe) und Medienberichterstattung (GDELT) zu fünf großen Künstlern mit der relativen Preisentwicklung von Kino, Theater, Konzert und Zirkus in Deutschland von 2017 bis 2025 zusammen?

Gruppenrepository für das Semesterprojekt im Modul **DIS 3.3 Data Integration** an der TH Köln. Diese README ist die zentrale Projektübersicht. Die ausführlichen Beschreibungen der Datensätze liegen in den GitHub-Bereichen der jeweils verantwortlichen Gruppenmitglieder.

## Inhalt

- [Team](#team)
- [Thema](#thema)
- [Daten](#daten)
- [Forschungsfragen](#forschungsfragen)
- [Plan](#plan)
- [Lizenzen](#lizenzen)

## Team

| Person | Aufgabe |
|---|---|
| Melissa | Datensatz GDELT (Medienberichterstattung) |
| Idman | Datensatz Wikimedia Pageviews (Online-Aufmerksamkeit) |
| Tanja | Destatis VPI Datensätze: Gesamtindex und Teilindex Kulturveranstaltungen |
| Esma | Einrichtung des Gruppenrepositorys. Datensatz Wikipedia-Tourtabellen, nur bei Bedarf |
| Muhammed | Datensatz HICP – Cinemas, theatres and concerts, nur bei Bedarf |

## Thema

**Thema:** Zusammenhangsanalyse zwischen Online-Aufmerksamkeit, Medienberichterstattung und der relativen Preisentwicklung von Kulturangeboten in Deutschland (2017–2025).

Wir verbinden drei offene Datenquellen:

- **Medienberichterstattung:** Wie oft wird über ausgewählte Künstler berichtet?
- **Online-Aufmerksamkeit:** Wie oft werden ihre deutschsprachigen Wikipedia-Artikel aufgerufen?
- **Preisentwicklung:** Wie entwickeln sich die Preise für Kino, Theater, Konzert und Zirkus im Vergleich zu den allgemeinen Verbraucherpreisen?

Ziel ist es, gemeinsame Entwicklungen und zeitliche Abfolgen dieser Größen sichtbar zu machen. Wir untersuchen Zusammenhänge, keine Ursachen.

### Untersuchungsrahmen

| Aspekt | Festlegung |
|---|---|
| Region | Nur Deutschland. Nachbarländer höchstens kurz als Kontext, nicht als Teil der Untersuchung |
| Zeitraum | Januar 2017 bis Dezember 2025, monatlich |
| Künstler | Taylor Swift, Ed Sheeran, Elton John, Bruce Springsteen, Lady Gaga (siehe unten) |
| Datensätze | Zunächst nur die drei Kerndatensätze unten. Weitere Datensätze aus der Gruppe nur bei tatsächlichem Bedarf |

**Auswahl der Künstler:** lebende, aktiv tourende Künstler mit Konzerten in Deutschland im Zeitraum, einem deutschsprachigen Wikipedia-Artikel und Treffern in deutschen Medien bei GDELT. Grundlage war eine GDELT-Stichprobe mit 22 Kandidaten (Melissa).

| Künstler | Konzerte in Deutschland im Zeitraum |
|---|---|
| Taylor Swift | 2024 (Gelsenkirchen, Hamburg, München) |
| Ed Sheeran | 2022 (Gelsenkirchen, München, Frankfurt), 2025 (Stuttgart, Hamburg, Düsseldorf) |
| Elton John | 2019 (Bremen, Stuttgart, Oberhausen, Hannover, München, Wiesbaden), 2022 (Frankfurt, Leipzig), 2023 (München, Hamburg, Berlin, Köln; Mannheim abgesagt) |
| Bruce Springsteen | 2023 (Düsseldorf, Hamburg, Hockenheim, München) |
| Lady Gaga | 2018 (Hamburg), 2022 (Düsseldorf), 2025 (Berlin) |

Oasis fällt weg: Die Band hatte im Zeitraum keine Konzerte in Deutschland.

## Daten

Jeder Datensatz deckt eine Seite der Forschungsfrage ab. Die ausführlichen Profile mit Quelle, Lizenz, Data Dictionary und FAIR-Prüfung liegen in den verlinkten GitHub-Bereichen.

| Datensatz | Herausgeber | Lizenz | Formate | Profiliert von | Rolle im Projekt |
|---|---|---|---|---|---|
| **GDELT 2.0 Global Knowledge Graph** | The GDELT Project | [GDELT Terms of Use](https://www.gdeltproject.org/about.html#termsofuse) (freie Nutzung mit Quellenangabe) | CSV (Rohdateien), BigQuery-Tabellen, JSON (API) | Melissa – [Profil](https://github.com/Melissakasterin/data-integration-labs/blob/main/labs/01/dataset.md) | Medienberichterstattung: Artikel pro Monat und Künstler |
| **Wikimedia Pageviews** | Wikimedia Foundation | [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) | JSON (API), CSV, komprimierte Textdateien (Dumps) | Idman – [Profil](https://github.com/idmanhadafo1-cell/data-integration-labs/blob/main/labs/01/dataset.md) | Online-Aufmerksamkeit: Aufrufe der deutschsprachigen Wikipedia-Artikel |
| **Destatis Verbraucherpreisindex** (61111-0004: CC13-09421 Kino, Theater, Konzert, Zirkus; 61111-0002: VPI gesamt) | Statistisches Bundesamt (Destatis) | [Datenlizenz Deutschland – Namensnennung 2.0](https://www.govdata.de/dl-de/by-2-0) | CSV, Flat-CSV, XLSX (GENESIS-Online); wir nutzen Flat-CSV über die GENESIS-REST-API | Tanja – [Profil - VPI Kulturveranstaltungen](https://github.com/dreilingt/data-integration-labs/blob/main/labs/01/dataset.md) und [Profil - VPI Gesamt](https://github.com/dreilingt/data-integration-labs/blob/main/labs/01/dataset_2.md) | Preisindizes: Kulturveranstaltungen (`kultur_index`) und insgesamt (`vpi_gesamt`) |
| **HICP – Kino, Theater, Konzerte (CP09421), Deutschland** | Eurostat | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.de) (freie Nutzung mit Quellenangabe und Hinweis auf Änderungen) | JSON-stat (API), CSV, TSV | Muhammed Salih – [Eurostat prc_hicp_midx](https://ec.europa.eu/eurostat/databrowser/view/prc_hicp_midx/default/table?lang=de) | Gegenprobe zum Destatis-Kulturindex (`src/get_hicp.py`) |
| **Wikipedia-Tourtabellen** (9 englischsprachige Tour-Artikel, Liste in `src/scrape_tours.py`) | Wikipedia (Autorinnen und Autoren der englischsprachigen Wikipedia) | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.de) (ShareAlike: Weitergabe nur unter gleicher Lizenz) | HTML-Tabellen (Scraping) | Esma – Auswahl der Tour-Artikel über [List of highest-grossing concert tours](https://en.wikipedia.org/wiki/List_of_highest-grossing_concert_tours) | Konzerte pro Monat und Künstler, auch in Deutschland |


**Warum der VPI?** Der Kulturpreisindex steigt auch dann, wenn alles teurer wird. Erst geteilt durch den VPI-Gesamtindex zeigt er, ob Kulturangebote **relativ** zu den übrigen Preisen teurer oder günstiger werden.

**Wie wir GDELT abfragen:** Wir zählen nur Artikel in deutscher Originalsprache aus deutschen Medien (Domain `.de` sowie faz.net, handelsblatt.com, dw.com, finanzen.net, topagrar.com, agrarheute.com). Ein Artikel zählt, wenn der Name des Künstlers in der URL steht (z. B. `taylor-swift`). Das GDELT-Feld `Persons` nutzen wir nicht, weil Namen bei der maschinellen Übersetzung verfälscht werden.

### Tabellenstrukturen

Die Tabellenstrukturen für unsere Datensätze haben wir gemeinsam festgelegt. Gemeinsamer Schlüssel ist der Monat (`month`, Format `JJJJ-MM`), bei B und C zusätzlich der Künstler (`artist`).

| Tabelle | Spalten | Inhalt |
|---|---|---|
| A – Destatis | `month`, `kultur_index`, `vpi_gesamt` | Preisindizes, 2020 = 100 |
| B – Wikimedia | `month`, `artist`, `pageviews` | Aufrufe pro Monat und Künstler |
| C – GDELT | `month`, `artist`, `article_count`, `avg_tone` | Artikel pro Monat und Künstler, mittlerer Ton |
| D – Zusammengeführt | `month`, `artist`, `pageviews`, `article_count`, `kultur_index`, `vpi_gesamt` | A, B und C über `month` und `artist` verbunden |
| E – Künstlerliste | `artist`, `wikipedia_title`, `Auswahlkriterium`, `Quelle` | Die fünf Künstler mit Begründung |


### Daten im Repository

| Datei | Inhalt |
|---|---|
| [`data/Konzertpreise_Aufmerksamkeit.xlsx`](data/Konzertpreise_Aufmerksamkeit.xlsx) | Arbeitstabelle mit A–E, erster Analyse und GDELT-Kandidatenliste |
| [`data/wikimedia_pageviews.csv`](data/wikimedia_pageviews.csv) | Tabelle B, 01/2017–01/2026 |
| [`data/gdelt_articles.csv`](data/gdelt_articles.csv) | Tabelle C, 01/2017–01/2026 |
| [`data/gdelt_articles.sql`](data/gdelt_articles.sql) | BigQuery-Abfrage für Tabelle C |

**Bekannte Einschränkungen:**

- GDELT: Artikel, die den Namen nur im Text oder in der Überschrift nennen, fehlen. Die Überschrift zu prüfen hätte das freie BigQuery-Kontingent überschritten.
- GDELT: Vom 14.06. bis 01.07.2025 fehlen Daten (Ausfall bei GDELT). Juni 2025 ist deshalb zu niedrig.
- Destatis: 11 Monate in der Corona-Zeit (2020-04 bis 2020-06 und 2020-11 bis 2021-06) haben nur eingeschränkte Aussagekraft (Zeichen `()` in GENESIS-Online), weil Kinos, Theater und Konzerte damals geschlossen waren. Die Flat-CSV der API (`src/get_destatis_kultur.sh`) hat dafür keine Spalte, deshalb fehlt dieses Kennzeichen in `data/processed/destatis_kulturpreise.csv`.

### Bereinigung (Lab 7)

Rohdaten liegen nach dem Abruf in `data/raw/` (nicht in Git), bereinigte Tabellen in `data/processed/`.

#### Quelle A · Destatis VPI gesamt (Tanja)

**Herkunft:** Statistisches Bundesamt (Destatis), GENESIS-Online, Tabelle [61111-0002](https://genesis.destatis.de/datenbank/online/statistic/61111/table/61111-0002) "Verbraucherpreisindex: Deutschland, Monate", 2017–2025, Basis 2020 = 100. Abgerufen am 12.12.2026 über die GENESIS-REST-API (Methode `tablefile`, Format Flat-CSV, [Dokumentation](https://genesis.destatis.de/datenbank/online/docs/GENESIS-Webservices_Einfuehrung.pdf)) mit `src/get_destatis_vpi_gesamt.sh`. Die API liefert eine ZIP-Datei mit einer CSV; sie liegt unverändert in `data/raw/` (nicht in Git). Lizenz: [Datenlizenz Deutschland – Namensnennung 2.0](https://www.govdata.de/dl-de/by-2-0).

**Neu erzeugen:**
```bash
# einmalig: kostenlos auf genesis.destatis.de registrieren und den API-Token im Profil kopieren
read -s -p "GENESIS token: " GENESIS_TOKEN; echo; export GENESIS_TOKEN
bash src/get_destatis_vpi_gesamt.sh   # lädt data/raw/61111-0002_de_flat.zip (nur, wenn noch nicht vorhanden)
python src/clean_vpi_gesamt.py        # schreibt data/processed/vpi_gesamt.csv
```

**Bereinigungslog** (Ausgabe von `clean_vpi_gesamt.py`):

| Schritt | Zeilen |
|---|---|
| Rohdaten gelesen (108 Monate × 3 Werte) | 324 |
| nur Indexzeilen (`2020=100`), 216 `%`-Zeilen entfernt | 108 |
| Spalten `month`, `vpi_gesamt`; chronologisch sortiert (Jahr, Monat) | 108 |

**Regeln (in `check_vpi()` als `assert`, vor dem Schreiben):** 
- Schlüssel `month` eindeutig, Format `JJJJ-MM` 
- Genau 108 Monate 2017-01 bis 2025-12 
- `vpi_gesamt` ohne fehlende Werte, `-` nur in `%`-Zeilen
- `vpi_gesamt` zwischen 90 und 130 
- Mittelwert 2020 = 100,0 
- Aus dem Index berechnete Veränderung zum Vorjahresmonat stimmt bis auf 0,1 mit einer der `%`-Angaben von Destatis überein (vergleicht Spalten) 
- Alle Indexzeilen der Rohdaten übernommen

**Eine Regel hat angeschlagen:** Ohne Toleranz scheiterte die Regel zur Vorjahresveränderung bei 2022-04: aus dem Index berechnet (108,8 / 102,4 x 100) − 100 = 6,25%, gerundet 6,2%; bei Destatis 6,3%. In allen anderen Monaten stimmen die Werte genau überein. Wir werten das als Rundungsdifferenz: Der Index ist nur mit einer Nachkommastelle veröffentlicht, und Destatis weist beim Rechnen mit Indexreihen selbst auf "geringfügige Rundungsdifferenzen" hin ([Erläuterungen, Statistischer Bericht Verbraucherpreisindex](https://www.statistischebibliothek.de/mir/servlets/MCRFileNodeServlet/DEHeft_derivate_00051294/2170700191104.pdf)). Wir haben die Regel korrigiert (Toleranz 0,1), nicht die Daten.

**Fehlende Werte:** keine. `vpi_gesamt` hat in allen 108 Monaten einen Wert. Das Zeichen `-` kommt 13-mal vor, aber nur in den `%`-Zeilen, die wir nicht verwenden; nach der Destatis-Zeichenerklärung bedeutet es "nichts vorhanden" (0% Veränderung), nicht "unbekannt".

**Bekannte Probleme:**
- Die Flat-Datei enthält pro Monat drei Werte: den Index und zwei Veränderungsraten in `%`. Beide `%`-Zeilen sind gleich beschriftet (`in`) und nicht zu unterscheiden; wir verwenden nur den Index.
- Die Zeilen der Rohdatei sind nicht sortiert.
- Aus dem gerundeten Index berechnete Veränderungsraten können um bis zu 0,1 Prozentpunkte von Destatis abweichen.
- Für einen neuen Abruf braucht jede Person einen eigenen GENESIS-Token (nie in Git speichern).

**Data Dictionary – `data/processed/vpi_gesamt.csv`** (eine Zeile = ein Monat)

| Spalte | Typ | Einheit | Beschreibung |
|---|---|---|---|
| `month` | Text `JJJJ-MM` | – | Kalendermonat (Schlüssel) |
| `vpi_gesamt` | Kommazahl, 1 Nachkommastelle | Index, 2020 = 100 | Verbraucherpreisindex für Deutschland, insgesamt |

#### Quelle A · Destatis Kulturveranstaltungen (Muhammed)

**Herkunft:** Statistisches Bundesamt (Destatis), GENESIS-Online, Tabelle [61111-0004](https://genesis.destatis.de/datenbank/online/statistic/61111/table/61111-0004) "Verbraucherpreisindex: Deutschland, Monate", Reihe CC13-09421 (Kino, Theater, Konzert, Zirkus u. Ä.), 2017–2025, Basis 2020 = 100. Abgerufen am 14.12.2026 über die GENESIS-REST-API (Methode `tablefile`, Format Flat-CSV) mit `src/get_destatis_kultur.sh`. Die ZIP-Datei liegt unverändert in `data/raw/` (nicht in Git). Lizenz: [Datenlizenz Deutschland – Namensnennung 2.0](https://www.govdata.de/dl-de/by-2-0).

**Neu erzeugen:**
```bash
read -s -p "GENESIS token: " GENESIS_TOKEN; echo; export GENESIS_TOKEN
bash src/get_destatis_kultur.sh   # lädt data/raw/61111-0004_de_flat.zip (nur, wenn noch nicht vorhanden)
python src/clean_destatis.py      # schreibt data/processed/destatis_kulturpreise.csv und destatis_cleaning_log.csv
```

**Bereinigungslog** (`data/processed/destatis_cleaning_log.csv`):

| Schritt | Zeilen |
|---|---|
| Rohdaten gelesen (Reihe CC13-09421) | 108 |
| nur Indexzeilen (`2020=100`), 0 andere Zeilen entfernt | 108 |
| Spalten `month`, `kultur_index`; nach Monat sortiert | 108 |
| `destatis_kulturpreise.csv` geschrieben | 108 |

**Regeln (in `check()` als `assert`, vor dem Schreiben):**
- Schlüssel `month` eindeutig, Format `JJJJ-MM`
- Genau 108 Monate 2017-01 bis 2025-12
- `kultur_index` ohne fehlende Werte und größer als 0
- Zahlen mit Dezimalkomma werden mit `errors="raise"` umgewandelt: ein Zeichen wie `-` oder `...` bricht das Skript ab, statt still zu `NaN` zu werden

**Fehlende Werte:** keine. `kultur_index` hat in allen 108 Monaten einen Wert (95,6 im Februar 2017 bis 119,0 im Dezember 2025; Mittelwert 2020 = 100,0).

**Bekannte Probleme:**
- 11 Monate in der Corona-Zeit (2020-04 bis 2020-06 und 2020-11 bis 2021-06) haben nur eingeschränkte Aussagekraft (in GENESIS-Online mit `()` markiert). Die Flat-CSV der API hat dafür keine Spalte, deshalb fehlt das Kennzeichen in `destatis_kulturpreise.csv` (siehe oben unter „Daten im Repository“).
- Für einen neuen Abruf braucht jede Person einen eigenen GENESIS-Token (nie in Git speichern).

**Data Dictionary – `data/processed/destatis_kulturpreise.csv`** (eine Zeile = ein Monat)

| Spalte | Typ | Einheit | Beschreibung |
|---|---|---|---|
| `month` | Text `JJJJ-MM` | – | Kalendermonat (Schlüssel) |
| `kultur_index` | Kommazahl, 1 Nachkommastelle | Index, 2020 = 100 | Verbraucherpreisindex für Kino, Theater, Konzert, Zirkus u. Ä. (CC13-09421) |

#### Quelle B · Wikimedia Pageviews (Idman)

**Herkunft:** [Wikimedia Analytics API](https://doc.wikimedia.org/analytics-api), Endpunkt `per-article`, Projekt `de.wikipedia`, `all-access`, monatlich, 01/2017–01/2026. Wir laden `agent=user` (Menschen) und zum Abgleich `agent=all-agents` (Menschen + Bots). Lizenz: [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/).

**Neu erzeugen:**

```bash
pip install -r requirements.txt
python src/get_pageviews.py      # lädt 10 JSON-Dateien einmal nach data/raw/pageviews/
python src/clean_pageviews.py    # schreibt data/processed/wikimedia_pageviews.csv
```

**Bereinigungslog** (`data/processed/pageviews_cleaning_log.csv`):

| Schritt | Zeilen |
|---|---|
| Roh-JSON gelesen (5 Artikel × 2 Agenten × 109 Monate) | 1.090 |
| eine Zeile pro Monat und Künstler | 545 |
| auf alle Monate × Künstler erweitert (fehlende bleiben NaN) | 545, 0 fehlende Monate |
| Ausreißer markiert (> 3 × Median des Künstlers), nicht entfernt | 545, 41 markiert |

**Regeln (am Ende von `clean_pageviews.py` als `assert`):** Schlüssel `month` + `artist` eindeutig · `month` im Format `JJJJ-MM` · genau unsere fünf Künstler · 109 Monate pro Künstler · Aufrufe > 0, fehlende bleiben NaN · `pageviews` ≤ `pageviews_all_agents` (vergleicht zwei Spalten) · kein Monat über 5 Mio. Aufrufe · keine fehlenden Monate.

**Bekannte Probleme:** Gezählt wird nur der deutschsprachige Artikel; er wird auch in Österreich und der Schweiz gelesen. Spitzen wie Elton John 04/2021 (623.833 Aufrufe) sind echte Ereignisse oder Bot-Verkehr, der als `user` durchgerutscht ist: bei Analysen markieren (`spike`), nicht löschen. Ein falscher Artikeltitel liefert keinen Fehler, sondern 404: das Skript bricht dann ab.

**Data Dictionary – `wikimedia_pageviews.csv`**

| Spalte | Typ | Beschreibung |
|---|---|---|
| `month` | Text `JJJJ-MM` | Kalendermonat (Schlüssel) |
| `artist` | Text | Künstler, wie in Tabelle E (Schlüssel) |
| `pageviews` | Ganzzahl | Aufrufe des deutschsprachigen Artikels im Monat, nur Menschen (`agent=user`) |
| `pageviews_all_agents` | Ganzzahl | dasselbe inkl. Bots, nur zur Kontrolle |
| `missing` | bool | `True`, wenn die API für diesen Monat nichts geliefert hat |
| `spike` | bool | `True`, wenn der Monat über dem 3-Fachen des Medians des Künstlers liegt |

#### Quelle C · GDELT (Melissa)

**Herkunft:** [GDELT 2.0 Global Knowledge Graph](https://www.gdeltproject.org/data.html), Tabelle `gdelt-bq.gdeltv2.gkg_partitioned` in Google BigQuery, abgefragt am 09.11.2026 mit [`data/gdelt_articles.sql`](data/gdelt_articles.sql) (282,47 GB). Gezählt werden deutschsprachige Artikel deutscher Medien, deren URL den Namen des Künstlers enthält (z. B. `taylor-swift`), pro Monat und Künstler, dazu der mittlere Ton (`V2Tone`). Nutzung gemäß den [GDELT Terms of Use](https://www.gdeltproject.org/about.html#termsofuse): Zitat des GDELT Project mit Link.

**Ausgangsdatei:** [`data/gdelt_articles.csv`](data/gdelt_articles.csv), 545 Zeilen. BigQuery lieferte 527 Zeilen; die 18 Monate ohne Treffer fehlten und wurden damals per Python als 0 ergänzt. Der unbearbeitete Export liegt nicht mehr vor, ein neuer Abruf kostet 282 GB des Kontingents. Die Datei bleibt deshalb als einzige Kopie in Git und wird vom Skript nur gelesen, nie verändert.

**Neu erzeugen:**

```bash
python src/clean_gdelt.py    # schreibt data/processed/gdelt_articles.csv und gdelt_cleaning_log.csv
```

Die Abfrage selbst läuft in der BigQuery-Konsole: Inhalt von `data/gdelt_articles.sql` einfügen, vorher die Schätzung der Datenmenge prüfen (Dry Run).

**Bereinigungslog** (`data/processed/gdelt_cleaning_log.csv`):

| Schritt | Zeilen |
|---|---|
| Ausgangsdatei gelesen | 545 |
| Leerzeichen entfernt, Typen gesetzt (`article_count` Int64, `avg_tone` Float64) | 545 |
| Zeitraum 2017-01 bis 2025-12 (5 entfernt: Januar 2026) | 540 |
| Duplikate auf `month` + `artist` entfernt (0) | 540 |
| Raster 5 Künstler × 108 Monate, fehlende Monate bleiben leer (0 ergänzt) | 540 |
| markiert: 18 Monate ohne Artikel (`no_articles`), 5 Zeilen im Ausfallmonat (`gdelt_outage`) | 540 |

**Regeln (am Ende von `clean_gdelt.py` als `assert`):** Schlüssel `month` + `artist` eindeutig · `month` im Format `JJJJ-MM` und im Zeitraum · genau unsere fünf Künstler, jeder mit allen Monaten · `article_count` ganze Zahl ≥ 0, nie leer · `avg_tone` zwischen −100 und +100 · `avg_tone` fehlt genau dann, wenn `article_count` = 0 (vergleicht zwei Spalten) · Zeilen mit Treffern = Zeilen aus BigQuery im Zeitraum (Abgleich mit der Quelle; 527 in der ganzen Datei) · nur Juni 2025 als Ausfall markiert. Das Skript zeigt bei jedem Lauf, dass Regel 1 bei einem doppelten Schlüssel anschlägt.

**Fehlende Werte:** `avg_tone` fehlt in 18 Zeilen (3,3 % von 540), immer in Monaten mit 0 Artikeln: Ohne Artikel gibt es keinen Ton. Die Werte bleiben leer und werden nicht mit 0 gefüllt; `no_articles` kennzeichnet sie.

**Bekannte Probleme:**
- GDELT-Ausfall vom 14.06. bis 01.07.2025: Juni 2025 ist für alle Künstler zu niedrig (`gdelt_outage`), z. B. Elton John 1 Artikel.
- Artikel, die den Namen nur im Text oder in der Überschrift nennen, fehlen; Themen- oder Übersichtsseiten mit dem Namen in der URL können mitzählen.
- Die Spitze bei Taylor Swift im Juli 2024 (3.117 Artikel) fällt mit ihren Konzerten in Gelsenkirchen, Hamburg und München zusammen und ist echt.
- Zeitraum 01/2017–12/2025 (Gruppenentscheidung vom 14.12.2026). Die Ausgangsdatei reicht bis 01/2026; das Skript schneidet über `START, END` ab.

**Data Dictionary – `data/processed/gdelt_articles.csv`** (eine Zeile = ein Monat eines Künstlers)

| Spalte | Typ | Beschreibung |
|---|---|---|
| `month` | Text `JJJJ-MM` | Kalendermonat (Schlüssel) |
| `artist` | Text | Künstler, wie in Tabelle E (Schlüssel) |
| `article_count` | Ganzzahl | Anzahl verschiedener Artikel-URLs deutscher Medien mit dem Namen in der URL |
| `avg_tone` | Kommazahl | mittlerer GDELT-Ton der Artikel, −100 (negativ) bis +100 (positiv); leer, wenn es keinen Artikel gibt |
| `no_articles` | bool | `True`, wenn der Monat 0 Artikel hat |
| `gdelt_outage` | bool | `True` im Monat des GDELT-Ausfalls (Juni 2025) |

#### Quelle F · Wikipedia-Tourtabellen (Web Scraping)

**Herkunft:** englischsprachige Wikipedia-Artikel der Tourneen unserer fünf Künstler (9 Seiten, Liste in `src/scrape_tours.py`), Lizenz [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

Abgerufen werden die Artikelseiten unter `/wiki/`; robots.txt wird vor jedem Download im Code geprüft (`RobotFileParser`). User-Agent mit Kontakt-E-Mail, Timeout, 2 Sekunden Pause, bei 429/503 warten und neu versuchen, andere Fehler brechen ab. Jede Seite wird nur einmal geladen (Cache in `data/raw/html/`).

Quellencheck: [SOURCE_CHECK (Lab 5)](https://github.com/idmanhadafo1-cell/data-integration-labs/blob/main/labs/05/SOURCE_CHECK.md).

**Seitenversionen** (aus `data/raw/provenance.csv`, abgerufen am 13.12.2026):
| Künstler | Artikel | Revisions-ID |
|---|---|---|
| Taylor Swift | Reputation Stadium Tour | [1385921451](https://en.wikipedia.org/w/index.php?oldid=1385921451) |
| Taylor Swift | The Eras Tour | [1391125436](https://en.wikipedia.org/w/index.php?oldid=1391125436) |
| Bruce Springsteen | Springsteen and E Street Band 2023–2025 Tour | [1383849736](https://en.wikipedia.org/w/index.php?oldid=1383849736) |
| Ed Sheeran | ÷ Tour | [1374153697](https://en.wikipedia.org/w/index.php?oldid=1374153697) |
| Ed Sheeran | +−=÷× Tour | [1379762783](https://en.wikipedia.org/w/index.php?oldid=1379762783) |
| Elton John | Farewell Yellow Brick Road | [1386971280](https://en.wikipedia.org/w/index.php?oldid=1386971280) |
| Lady Gaga | Joanne World Tour | [1387705750](https://en.wikipedia.org/w/index.php?oldid=1387705750) |
| Lady Gaga | The Chromatica Ball | [1387175701](https://en.wikipedia.org/w/index.php?oldid=1387175701) |
| Lady Gaga | The Art of Personal Chaos (früher „The Mayhem Ball“) | [1390432356](https://en.wikipedia.org/w/index.php?oldid=1390432356) |

**Neu erzeugen:**

```bash
SCRAPER_CONTACT="you@example.org" python src/scrape_tours.py                  # alle 9 Seiten (eigene E-Mail eintragen)
SCRAPER_CONTACT="you@example.org" python src/scrape_tours.py "Taylor Swift"   # nur ein Künstler
python src/clean_tours.py         # schreibt data/processed/shows.csv, engagements.csv, shows_monthly.csv
```
`clean_tours.py` liest **alle** CSV in `data/raw/tables/`, nicht nur die des letzten Scraper-Laufs, und überschreibt `data/processed/` komplett. Vor dem Bereinigen also prüfen, welche Künstler dort liegen.

**Bereinigungslog** (`data/processed/cleaning_log.csv`, alle fünf Künstler, Stand 16.12.2026):

| Schritt | Zeilen |
|---|---|
| Rohtabellen gelesen (29 Tabellen, 9 Seiten) | 1346 |
| „Total“-Zeilen entfernt (für die Prüfung aufbewahrt) | 1337 |
| Datum, Besucher, Umsatz geparst (0 Daten nicht erkannt) | 1337 |
| gleiche Zahl zweimal am selben Ort (Wembley 2024) nur einmal gezählt | 1337 |
| Besucherzahl nur am ersten Abend eines Ortes (474 kopierte Werte geleert) | 1337 |
| Zeitraum 01/2017–12/2025, Duplikate (0) | 1306 |

Ergebnis: Taylor Swift 202 Konzerte + 3 abgesagte, Springsteen 130 + 33, Ed Sheeran 442 + 9, Lady Gaga 134 + 11, Elton John 330 + 12; in Deutschland 7, 8, 35, 4 bzw. 19 Konzerte (Elton John: dazu 1 abgesagtes, Mannheim 13.05.2023).

**Elton John (Farewell Yellow Brick Road):** Die Tabelle der abgesagten Konzerte heißt dort „Cause“ statt „Reason“; der Scraper erkennt beides. Die Tabelle 2020 hat nur „Date“ als Überschrift, das Jahr steht in der Tabellenüberschrift („List of 2020 concerts“) und wird von dort übernommen. Die Summe der Besucherzahlen (6.014.058) liegt 0,3 % über der „Total“-Zeile der Seite (5.994.810); kein Konzert ist doppelt gezählt, auch der Umsatz liegt 0,1 % über der Seite. Wir werten die „Total“-Zeile als nicht ganz aktuell und erlauben für diese Seite 0,5 % statt 0,1 % (`TOTAL_TOLERANCE` in `src/clean_tours.py`).

**Regeln (als `assert`):** jedes Konzert hat ein Datum · Schlüssel `artist` + `date` + `venue` eindeutig · alle Daten im Zeitraum · jedes gespielte Konzert hat Land und Ort · Besucherzahl nie 0 (fehlend bleibt NaN) · Besucher ≤ Kapazität (vergleicht zwei Spalten) · höchstens 200.000 Besucher pro Konzert · abgesagte Konzerte ohne Besucherzahl · Summe der Besucher pro Tour ≤ „Total“-Zeile der Seite (vergleicht Zeilen mit der Seite) · Anzahl Konzerte pro Tour wie auf der Seite gezählt.

**Bekannte Probleme:**
- Eine Regel hat angeschlagen („höchstens 200.000 Besucher pro Konzert“): Die Eras-Tour-Seite nennt für Wembley im Juni **und** im August 2024 dieselbe Zahl (753.112), die für alle 8 Abende gilt. Wir zählen sie einmal. Die Summe der Eras Tour erreicht damit 91,3 % der „Total“-Zeile, weil für einige Orte keine Zahl angegeben ist.
- Wikipedia nennt **eine Besucherzahl für mehrere Abende** am selben Ort (verbundene Zellen). Wir behalten sie nur am ersten Abend; `shows_in_figure` sagt, für wie viele Abende sie gilt. Wer pro Abend summiert, zählt sonst doppelt.
- Einige Seiten haben keine Umsatzspalte (z. B. Eras Tour); Umsätze stehen in verschiedenen Währungen (`currency`), nicht umgerechnet.
- Seiten ändern sich: die erwarteten Konzertzahlen in `clean_tours.py` gelten für die oben genannten Seitenversionen (Tabelle „Seitenversionen“).
- Die Mayhem Ball-Seite leitet auf „The Art of Personal Chaos“ weiter. Ihre „Total“-Zeile zählt erst ab dem Tourstart am 16.07.2025; die Werbekonzerte davor (Coachella, Mexiko-Stadt, Copacabana) stehen in einer eigenen Tabelle und werden für diese Prüfung ausgelassen (`TOTAL_FROM` in `clean_tours.py`). 30 Konzerte ab Januar 2026 liegen außerhalb des Zeitraums.
- Das Gratiskonzert von Lady Gaga an der Copacabana (03.05.2025) hatte rund 2,5 Millionen Besucher. Die Zahl ist echt; sie bleibt erhalten und ist als einzige Ausnahme von der Regel „höchstens 200.000 Besucher pro Konzert“ ausgenommen.

**Data Dictionary – `shows.csv`** (eine Zeile = ein Konzerttermin)

| Spalte | Typ | Beschreibung |
|---|---|---|
| `artist` | Text | Künstler |
| `tour` | Text | Titel der Wikipedia-Seite |
| `date` | Datum | Konzerttag |
| `month` | Text `JJJJ-MM` | Monat (Schlüssel zu A–C) |
| `city`, `country`, `venue` | Text | Ort |
| `opening_acts` | Text | Vorgruppen, fehlt wenn keine |
| `status` | Text | `played` oder `cancelled` |
| `cancel_reason` | Text | nur bei abgesagten Konzerten |
| `attendance` | Ganzzahl | Besucher (verkaufte Tickets), nur am ersten Abend eines Ortes |
| `capacity` | Ganzzahl | verfügbare Tickets, wenn angegeben |
| `shows_in_figure` | Ganzzahl | für wie viele Abende `attendance` gilt |
| `attendance_missing` | bool | keine Besucherzahl für diesen Ort |
| `revenue`, `currency` | Zahl, Text | Umsatz und Währung, wenn angegeben |
| `engagement_id` | Ganzzahl | Nummer des Ortes/Zeitraums (Abende mit gemeinsamer Besucherzahl) |

**`shows_monthly.csv`:** `artist`, `month`, `shows` (gespielte Konzerte), `countries`, `attendance` (Summe), `shows_germany` (Konzerte in Deutschland).

### Data Dictionary – `data/processed/dataset.csv`

Eine Zeile = ein Monat eines Künstlers. Schlüssel: `month` + `artist`. Erzeugt von `notebooks/pipeline.ipynb`. Leere Zellen bedeuten „kein Wert“, nie 0.

| Spalte | Typ | Einheit | Quelle | Beschreibung |
|---|---|---|---|---|
| `month` | Text `JJJJ-MM` | – | Schlüssel | Kalendermonat |
| `artist` | Text | – | Schlüssel | Künstler (Taylor Swift, Ed Sheeran, Elton John, Bruce Springsteen, Lady Gaga) |
| `pageviews` | Ganzzahl | Aufrufe | B · Wikimedia | Aufrufe des deutschsprachigen Wikipedia-Artikels des Künstlers im Monat, nur Menschen (`agent=user`, ohne Bots) |
| `article_count` | Ganzzahl | Artikel | C · GDELT | Zahl der Artikel deutscher Medien in deutscher Originalsprache mit dem Künstlernamen in der URL |
| `avg_tone` | Kommazahl | −100 bis +100 | C · GDELT | Mittlerer Ton dieser Artikel (GDELT `V2Tone`, erster Wert); unter 0 = eher negativ. Leer, wenn es im Monat keine Artikel gab |
| `shows` | Zahl | Konzerte | Wikipedia-Tourtabellen | Gespielte Konzerte des Künstlers im Monat, weltweit. 0 = kein Konzert. Leer, wenn für den Künstler keine Tourseiten gescrapt sind (`tour_data = False`) |
| `shows_germany` | Zahl | Konzerte | Wikipedia-Tourtabellen | Davon Konzerte in Deutschland; sonst wie `shows` |
| `attendance` | Zahl | Besucher | Wikipedia-Tourtabellen | Summe der Besucherzahlen der gespielten Konzerte im Monat. Gilt eine Zahl für mehrere Abende an einem Ort, zählt sie im Monat des ersten Abends. Leer in Monaten ohne Konzert und wenn für den Monat keine Besucherzahl vorliegt |
| `kultur_index` | Kommazahl | Index, 2020 = 100 | A · Destatis | Verbraucherpreisindex für Kino, Theater, Konzert, Zirkus u. Ä. (Tabelle 61111-0004, CC13-09421) |
| `vpi_gesamt` | Kommazahl | Index, 2020 = 100 | A · Destatis | Verbraucherpreisindex insgesamt (alle Waren und Dienstleistungen) |
| `hicp_kultur` | Kommazahl | Index, 2015 = 100 | Eurostat HICP | Harmonisierter Verbraucherpreisindex Deutschland, Kino, Theater, Konzerte (CP09421, `prc_hicp_midx`). Gegenprobe zu `kultur_index` |
| `hicp_low_reliability` | bool | – | Eurostat HICP | `True`, wenn Eurostat den Wert als wenig zuverlässig markiert (Flag `u`, Corona-Monate 2020/21) |
| `hicp_gesamt` | Kommazahl | Index, 2015 = 100 | Eurostat HICP | HICP Deutschland insgesamt (CP00) |
| `tour_data` | bool | – | berechnet | `True`, wenn die Tourseiten des Künstlers gescrapt sind; nur dann sind `shows` und `shows_germany` aussagekräftig |
| `realer_index` | Kommazahl | Index | berechnet | `kultur_index` / `vpi_gesamt` × 100: Kulturpreise relativ zu allen Preisen. Über 100 = Kultur teurer als der Durchschnitt (bezogen auf 2020) |
| `hicp_real` | Kommazahl | Index | berechnet | `hicp_kultur` / `hicp_gesamt` × 100, dasselbe mit dem HICP |
| `kultur_index_2017` | Kommazahl | Index, 2017 = 100 | berechnet | `kultur_index` geteilt durch seinen Mittelwert 2017, × 100 |
| `vpi_gesamt_2017` | Kommazahl | Index, 2017 = 100 | berechnet | `vpi_gesamt`, ebenso umgerechnet |
| `realer_index_2017` | Kommazahl | Index, 2017 = 100 | berechnet | `realer_index`, ebenso umgerechnet |
| `hicp_kultur_2017` | Kommazahl | Index, 2017 = 100 | berechnet | `hicp_kultur`, ebenso umgerechnet |
| `hicp_gesamt_2017` | Kommazahl | Index, 2017 = 100 | berechnet | `hicp_gesamt`, ebenso umgerechnet |
| `hicp_real_2017` | Kommazahl | Index, 2017 = 100 | berechnet | `hicp_real`, ebenso umgerechnet |
| `pageviews_2017` | Kommazahl | Index, 2017 = 100 | berechnet | `pageviews` geteilt durch den Mittelwert 2017 **desselben Künstlers**, × 100. So sind Künstler mit sehr unterschiedlich vielen Aufrufen vergleichbar |
| `article_count_2017` | Kommazahl | Index, 2017 = 100 | berechnet | `article_count`, ebenso je Künstler umgerechnet |

Zahlen sind auf 3 Nachkommastellen gerundet. Die Umrechnung auf 2017 = 100 macht Reihen mit verschiedenen Basisjahren (Destatis 2020, Eurostat 2015) vergleichbar.

## Forschungsfragen

**F1:** Gehen Veränderungen der Online-Aufmerksamkeit (Aufrufe deutschsprachiger Wikipedia-Artikel ausgewählter Künstler) und der Medienberichterstattung (Anzahl GDELT-Nachrichtenartikel zu diesen Künstlern) mit Veränderungen des relativen Preisindex für den Besuch von Kino, Theater, Konzert und Zirkus (Destatis CC13-09421 geteilt durch den VPI-Gesamtindex) in Deutschland von 2017 bis 2025 einher?

**F2:** Folgen die Wikipedia-Aufrufe ausgewählter Künstler zeitlich der Medienberichterstattung über sie, und wie stark reagieren beide auf große Tour-Ankündigungen und Tourneen in Deutschland (z. B. Taylor Swifts Eras Tour in Gelsenkirchen, Hamburg und München, Juli 2024)?

## Plan

### Geplantes Vorgehen

1. **Künstler festlegen:** Die fünf Künstler bestimmen.
2. **Daten aufbereiten:** Jede verantwortliche Person bereitet ihren Datensatz für 2017–2025 nach den gemeinsam festgelegten [Tabellenstrukturen](#tabellenstrukturen) auf.
3. **Relativen Preisindex bilden:** Destatis CC13-09421 geteilt durch den VPI-Gesamtindex.
4. **Zusammenführen:** Alle Quellen (Destatis, Pageviews, GDELT, Tourdaten, HICP) über `month` und `artist` zu einem gemeinsamen Datensatz verbinden (`data/processed/dataset.csv`, eine Zeile = ein Monat eines Künstlers).
5. **Auswerten:** F1 und F2 beantworten, also gemeinsame Entwicklungen und zeitliche Abfolgen untersuchen.

**Offen:** Die genauen Analysemethoden sind noch nicht festgelegt.

### Roadmap

**Erledigt**

- [x] Kerndatensätze, Untersuchungsrahmen und Forschungsfragen F1 und F2 festgelegt (Gruppentelefonat am 08.11.2026)
- [x] Tabellenstrukturen gemeinsam festgelegt
- [x] Gruppenrepository eingerichtet
- [x] Datensatzprofil GDELT erstellt
- [x] Datensatzprofil Wikimedia Pageviews verlinkt
- [x] Liste der fünf Künstler finalisiert
- [x] Erste Daten für Tabellen A, B und C aufbereitet (siehe [Daten im Repository](#daten-im-repository))
- [x] Datensatzprofil Destatis verlinken
- [x] Lizenzen aller drei Datensätze (GDELT, Wikimedia Pageviews, Destatis) prüfen und klären, ob und unter welcher Lizenz wir die kombinierten Daten veröffentlichen dürfen

**Offen**
- [ ] Abgabe Meilenstein 1 am 13.11.2026
- [ ] Danach: Daten zusammenführen und auswerten (siehe [Geplantes Vorgehen](#geplantes-vorgehen))

**Geplant bis Meilenstein 2 (Abgabe und World Café am 18.12.2026): gemeinsamer Datensatz**

- [ ] Daten per Web Scraping bzw. API beschaffen (Kurstermin Web Scraping, 27.11.) – jede Person für ihren Datensatz: Melissa (GDELT), Idman (Wikimedia Pageviews), Tanja (Destatis); Muhammed (HICP) und Esma (Konzerttouren) bei Bedarf
- [ ] Geeignete Dateiformate für den gemeinsamen Datensatz festlegen (Kurstermin Datenstrukturen und Formate, 04.12.) – Muhammed
- [ ] Daten bereinigen (Kurstermin Data Cleaning, 11.12.) – jede Person für ihren Datensatz
- [ ] Geeignete Schlüssel zum Verknüpfen der Datensätze finden (z. B. Künstler und Monat) – Melissa, Tanja
- [ ] Alle Daten zu einem gemeinsamen Datensatz zusammenführen – alle gemeinsam
- [ ] Pipeline als Jupyter Notebook erstellen, die den gemeinsamen Datensatz aus den Rohdaten baut – Idman, Muhammed (alle liefern den Code für ihren Datensatz)
- [ ] Data Dictionary erstellen (Beschreibung aller Spalten) – Esma (alle liefern die Spaltenbeschreibungen für ihre Tabelle)
- [ ] Datensatz dokumentieren und auf Zenodo veröffentlichen (inklusive DOI) – Esma, Melissa
- [ ] World Café am 18.12.2026 vorbereiten – Tanja, Idman
- [ ] Abgabe Meilenstein 2 und World Café am 18.12.2026 – alle

**Geplant bis Meilenstein 3 (Präsentation und Prüfung am 25.01.2027)**

- [ ] Hypothesen zu F1 und F2 konkretisieren und testen (Kurstermin Hypothesis Testing, 08.01.) – alle gemeinsam
- [ ] Visualisierungen erstellen (anschauliche und informative Tabellen und Diagramme) – Melissa, Idman, Tanja (je zu ihrem Datensatz)
- [ ] Ergebnisse interpretieren und Antworten auf F1 und F2 formulieren – Muhammed, Esma
- [ ] Demo des laufenden Notebooks vorbereiten, die in der Präsentation gezeigt wird – Idman
- [ ] Repository-Stand finalisieren (es zählt der Stand vom 22.01.2027) – Melissa, Esma (alle prüfen ihren Teil)
- [ ] Präsentation mit den Ergebnissen vorbereiten (Folien) – Tanja, Muhammed
- [ ] Präsentation proben (Wrap Up / QA, 22.01.) – alle
- [ ] Präsentation am 25.01.2027 – alle


## Lizenzen

Der Code in diesem Repository steht unter der MIT-Lizenz (siehe [LICENSE](https://github.com/Esmaa21/Data-Integration-3.3/blob/main/LICENSE)). Die MIT-Lizenz gilt nicht für die Daten. Sie stammen von Dritten und unterliegen weiterhin den Lizenzen bzw. Nutzungsbedingungen ihrer Quellen.

**Unser Datensatz** (`data/processed/dataset.csv` und die übrigen Dateien in `data/processed/`) steht unter [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.de). Grund: Die Konzertdaten stammen aus Wikipedia-Artikeln unter CC BY-SA 4.0. Die Bedingung "Share Alike" verlangt, dass ein daraus abgeleiteter Datensatz unter derselben oder einer kompatiblen Lizenz weitergegeben wird. Die übrigen Quellen erlauben das: Sie verlangen nur die Nennung der Quelle (Destatis und Eurostat zusätzlich einen Hinweis auf Änderungen) oder stellen keine Bedingungen (Wikimedia Pageviews, CC0). Non-Commercial- oder No-Derivatives-Bedingungen gibt es bei keiner Quelle.

Die Lizenz deckt nur unsere eigenen Beiträge ab (Auswahl, Bereinigung, Zusammenführung). Sie überträgt keine Rechte Dritter, auch nicht an den Nachrichtenartikeln hinter den GDELT-Zahlen. Die Quellenangaben unten müssen bei jeder Weitergabe erhalten bleiben.

### Quellenangaben

* **Destatis**
  * „Verbraucherpreisindex: Deutschland, Monate (Tabelle 61111-0004, Reihe CC13-09421)“ von Statistisches Bundesamt (Destatis), GENESIS-Online, https://genesis.destatis.de/datenbank/online/statistic/61111/table/61111-0004, [Datenlizenz Deutschland – Namensnennung – Version 2.0](https://www.govdata.de/dl-de/by-2-0). **Daten geändert:** ausgewählt, bereinigt und mit weiteren Datensätzen zusammengeführt.
  * „Verbraucherpreisindex: Deutschland, Monate (Tabelle 61111-0002)“ von Statistisches Bundesamt (Destatis), GENESIS-Online, https://genesis.destatis.de/datenbank/online/statistic/61111/table/61111-0002, [Datenlizenz Deutschland – Namensnennung – Version 2.0](https://www.govdata.de/dl-de/by-2-0). **Daten geändert:** ausgewählt, bereinigt und mit weiteren Datensätzen zusammengeführt.
* **Wikimedia Pageviews:** „Pageviews (per-article, monatlich)“ von der Wikimedia Foundation, [Analytics API](https://doc.wikimedia.org/analytics-api), [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/deed.de).
* **GDELT:** „GDELT 2.0 Global Knowledge Graph“ von [The GDELT Project](https://www.gdeltproject.org/), abgefragt über Google BigQuery, genutzt gemäß den [GDELT Terms of Use](https://www.gdeltproject.org/about.html#termsofuse) (freie Nutzung mit Zitat und Link).
* **Wikipedia-Tourtabellen:** Artikel „Reputation Stadium Tour“, „The Eras Tour“, „Springsteen and E Street Band 2023–2025 Tour“, „÷ Tour“, „+−=÷× Tour“, „Farewell Yellow Brick Road“, „Joanne World Tour“, „The Chromatica Ball“ und „The Art of Personal Chaos“ (früher „The Mayhem Ball“) von den Autorinnen und Autoren der englischsprachigen Wikipedia, https://en.wikipedia.org (Versionen in `data/raw/provenance.csv`), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.de). **Daten geändert:** Konzerttabellen ausgelesen, bereinigt und pro Monat gezählt.
* **Eurostat HICP:** „HICP – monatliche Daten (Index, 2015 = 100)“ (Datensatz `prc_hicp_midx`) von Eurostat, https://doi.org/10.2908/prc_hicp_midx, abgerufen am 11.12.2026, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.de). **Daten geändert:** ausgewählt, mit weiteren Datensätzen zusammengeführt und umgerechnet. Eurostat ist für die geänderten Daten nicht verantwortlich.
