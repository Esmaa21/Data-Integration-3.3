# World Café · Team Konzertpreise · 18.12.26

Vor Ort an der TH Köln, ab 13:00 Uhr. Datensatz: [Zenodo](https://zenodo.org/records/25328176), DOI 10.5281/zenodo.25328176. 

## Wer saß wo

| Mitglied | Runde 1 | Runde 2 | Runde 3 |
|---|---|---|---|
| Tanja | E | A | B |
| Idman | B | C | D |
| Melissa | C | D | E |
| Muhammed | A | B | C |

Esma war nicht dabei. Pro Runde blieb ein Tisch frei, das ist bei Teams mit vier Personen erlaubt.

## Tisch A · Quellen und Lizenzen (Muhammed, Runde 1 · Tanja, Runde 2)

**Was wir gezeigt haben:** Fünf Quellen, jede mit eigener Aufgabe für unsere Forschungsfrage. Anbieter, Abrufdatum und Lizenz jeder Quelle stehen im README (Abschnitt Lizenzen), für Destatis zusätzlich in `data/raw/SOURCES.txt`. Diese Datei schreiben die Download-Skripte (`src/get_destatis_*.sh`) automatisch.

**Problem / Besonderheit:** ShareAlike. Wegen der Wikipedia-Tourdaten muss der ganze Datensatz unter CC BY-SA 4.0 stehen. Im README stand zuerst CC BY 4.0, das haben wir vor der Veröffentlichung korrigiert.

**Frage des Hosts:** Ist der Eurostat-Datensatz von Eurostat selbst, oder verweist er auf eine andere Quelle? Gibt es besondere Nutzungsbedingungen? Antwort (Tanja): Den Datensatz veröffentlicht Eurostat selbst, wir beziehen ihn direkt von Eurostat, nicht über Dritte. Laut Nutzungsbedingungen müssen wir angeben, dass wir die Daten verändert haben, und dass Eurostat für die geänderten Daten nicht verantwortlich ist. Deshalb im README steht: „Daten geändert: ausgewählt, mit weiteren Datensätzen zusammengeführt und umgerechnet. Eurostat ist für die geänderten Daten nicht verantwortlich.“

**Erkenntnisse aus der Diskussion:** Die meisten Teams am Tisch nutzen offene Daten (Datenlizenz Deutschland 2.0, CC BY 4.0, PDDL) und dürfen sie mit Quellenangabe veröffentlichen. Schwierig wird es bei Quellen mit eigenen Nutzungsbedingungen.

**Ideen anderer Teams:**
- Projekt Fahrradsicherheit Köln: Unfallatlas unter Datenlizenz Deutschland 2.0. Die Pressemitteilungen der Stadt dürfen nur ausgewertet, nicht kommerziell genutzt werden.
- Projekt Erneuerbare Energien: Quellen unter PDDL 1.0 und CC BY 4.0, also mit Quellenangabe frei nutzbar.
- Projekt Filmdaten: TMDB, IMDb und Box Office Mojo haben eigene Lizenzen. Offene Frage: Funktioniert die API in ein paar Jahren noch, oder kommen Filter und Einschränkungen?

## Tisch B · Web Scraping (Idman, Runde 1 · Muhammed, Runde 2 · Tanja, Runde 3)

**Was wir gezeigt haben:** `src/scrape_tours.py` liest die Konzerttabellen von 9 englischsprachigen Wikipedia-Tourseiten (Swift, Springsteen, Sheeran, Elton John, Lady Gaga). Für Konzerttermine gibt es keine offene API, deshalb scrapen wir. Der Scraper ist höflich:
- Er prüft vor jedem Download robots.txt und holt nur `/wiki/`.
- Ohne Kontakt-E-Mail im User-Agent startet er nicht.
- Er wartet 2 Sekunden zwischen den Seiten, und bei 429/503 versucht er es später noch einmal.
- Jede Seite wird nur einmal geladen und gecacht, die Revisions-IDs stehen in `provenance.csv`.

Ergebnis: Aus 29 Tabellen mit 1.346 Zeilen wurden 1.306 Konzerttermine (1.238 gespielt, 68 abgesagt, 73 gespielte in Deutschland).

**Problem, das wir mitgebracht haben:** Jede Tabelle ist anders gebaut, z. B. heißt die Absage-Spalte bei Elton John „Cause“ statt „Reason“, und einmal steht das Jahr nur in der Überschrift. Außerdem scheiterte der Scraper einmal still: „÷ Tour“ und „+−=÷× Tour“ ergaben denselben Cache-Dateinamen, die zweite Seite überschrieb die erste ohne Fehlermeldung. Seitdem werden Sonderzeichen kodiert, und der Scraper bricht ab, statt eine Seite zu überspringen.

**Frage des Hosts:** Wie höflich ist der Scraper, wurdet ihr gesperrt? Antwort: robots.txt, Kontakt-E-Mail, 2 s Pause, Retry bei 429/503, jede Seite nur einmal. Gesperrt wurden wir nicht, es sind nur 9 Seiten, die je einmal geladen werden.

**Unsere Antworten im geteilten Dokument:**
- *Warum scrapen?* Für Tourdaten gibt es keine offene API.
- *Wie höflich?* robots.txt, Kontakt-E-Mail, 2 s Pause, Retry bei 429/503, jede Seite nur einmal laden.
- *Stille Fehler?* Der Fall mit den doppelten Cache-Namen. Gegenmittel: erwartete Konzertzahlen pro Seite als `assert` in `clean_tours.py` und Abbruch statt Überspringen.
- *Klappt es nächsten Monat noch?* Ändert sich die Tabelle, schlagen die Prüfungen an (Summenzeile gegen Einzelwerte, erwartete Zahlen). Die Revisions-IDs zeigen, welchen Stand wir genutzt haben.

**Erkenntnisse aus der Diskussion:** Unser Vorgehen entspricht dem der meisten Teams: Wir scrapen, weil die Konzertdaten sonst fehlen, und achten auf robots.txt, Pausen und Kontaktangabe. Unsere Abbruchmeldung bei fehlenden Tabellen wurde im Dokument als Beispiel für Prüfungen gegen stille Fehler notiert. Mitgenommen haben wir zwei Ideen: Retry mit wachsenden Pausen und eine Prüfung der Tabellenanzahl.

**Ideen anderer Teams:**
- Retry in 3 Durchläufen mit immer längeren Pausen (Backoff) statt einem festen Retry. Außerdem eigene, verständliche Fehlermeldungen.
- Den Scraper stoppen, wenn sich die Zahl der Tabellen auf einer Seite ändert.
- Bei Verboten in der robots.txt (z. B. IMDb, Immoscout) die Seitenbetreiber anfragen und die Daten nicht veröffentlichen.
- Zufällige Pausen (`random`) statt einer festen Pause. Vor dem Download prüfen, ob automatisierte Zugriffe erlaubt sind (Eurostat).
- Für kleine Tabellen auf offiziellen Seiten reicht `pandas.read_html`. Für größere Projekte wurde Crawl4AI genannt.

## Tisch C · Bereinigung und Validierung (Melissa, Runde 1 · Idman, Runde 2 · Muhammed, Runde 3)

**Was wir gezeigt haben:** Melissa zeigte in Runde 1 GDELT (8 Regeln, 545 → 540 Zeilen, Ausfall Juni 2025 markiert). Ich habe die Tour- und Pageview-Bereinigung ergänzt:
- Jedes Skript `src/clean_*.py` liest `data/raw` nur und schreibt nach `data/processed`.
- Jeder Schritt steht mit Zeilenzahl im Cleaning-Log.
- 49 `assert`-Regeln in den fünf Skripten.

**Zahl:** 474 kopierte Besucherzahlen geleert. Wikipedia schreibt bei mehreren Abenden am selben Ort die Gesamtzahl in jede Zeile. Bei den Pageviews sind 41 Monate mit Aufruf-Spitzen markiert, nicht gelöscht.

**Problem:** Lady Gaga an der Copacabana mit 2,5 Mio. Besuchern verletzt die Regel „höchstens 200.000“. Der Wert ist echt und als einzige Ausnahme dokumentiert.

**Frage des Hosts:** Was war die größte Überraschung in den Rohdaten? Antwort (Melissa): Ein GDELT-Ausfall im Juni 2025. Bei Taylor Swift fielen die Artikel von 197 im Mai auf 30 im Juni. Der Monat wird nicht gelöscht, sondern als Ausfall markiert (`gdelt_outage`) und in der Analyse weggelassen.

**Fehlende Werte (Frage im geteilten Dokument):** Eine leere Zelle kann Verschiedenes bedeuten, und wir behandeln die Fälle getrennt:
- `avg_tone` fehlt in 18 Monaten, weil es keine Artikel gab (`no_articles`).
- `attendance` fehlt in 387 Monaten, weil es kein Konzert gab.
- Juni 2025 ist wegen des GDELT-Ausfalls markiert (`gdelt_outage`).

**Erkenntnisse aus der Diskussion:** Unser Grundsatz, fehlende Werte leer zu lassen und zu kennzeichnen statt sie zu ersetzen, war am Tisch Konsens. Unsere Beispiele (GDELT-Ausfall, „kein Konzert“ heißt leer statt 0) stehen im Dokument. Der Vergleich hat uns gezeigt, dass wir die Regeln noch zentral dokumentieren können.

**Ideen anderer Teams:**
- Fahrradsicherheit in Köln-Ehrenfeld: Die Freitexte aus dem Raddialog sind unstrukturiert und deshalb schwer zu bereinigen.
- Ein Team hatte in einem Jahr kaputte IDs und in einem anderen gar keine IDs. Außerdem lagen alle Werte als Strings vor, auch die Zahlen.
- Ein Strich in den Rohdaten kann eine Bedeutung haben (kein US-Start) und ist dann kein fehlender Wert. Doppelte IMDb-IDs waren Wiederaufführungen.
- Schema-Drift, also verschiedene Spaltennamen in historischen Datensätzen, und verschiedene Schreibweisen für denselben Stadtteil.
- Bereinigungsregeln in einer eigenen Markdown-Datei festhalten.

## Tisch D · Integration (Melissa, Runde 2 · Idman, Runde 3)

**Was wir gezeigt haben:** Melissa zeigte in Runde 2 das Raster (540 Zeilen), `validate`, `indicator=True` und die Match-Rate. Ich habe ergänzt, wie die Konzerte hineinpassen:
- Schlüssel ist `month` (JJJJ-MM) + `artist`.
- Pageviews, GDELT und Touren laufen mit `one_to_one`, die Preisindizes mit `many_to_one`.
- Die Basisjahre sind auf 2017 = 100 umgerechnet (Destatis 2020 = 100, Eurostat 2015 = 100).

**Zahl:** Pageviews, GDELT, Destatis und HICP passen zu 540/540 Zeilen, Touren zu 153/540 (28 %).

**Problem:** Verschiedene Granularität: Konzerte haben eine Zeile pro Abend, alles andere eine pro Monat. Wir zählen pro Monat zusammen. Monate ohne Konzert bekommen `shows = 0`, die Besucherzahl bleibt leer.

**Frage des Hosts:** Gab es beim Kombinieren Probleme, was ist euch aufgefallen, was ist noch nicht gelöst? Antwort:
1. Granularität: Abende werden zu Monaten zusammengezählt. Touren passen deshalb nur zu 28 %, weil nicht jeden Monat getourt wird.
2. Die Preisindizes gelten für ganz Deutschland, deshalb `many_to_one`. Die Basisjahre wurden angeglichen.
3. Beim Left Join fallen Zeilen still raus. Der Indicator zeigte 5 Pageview-Zeilen vom Januar 2026 außerhalb des Zeitraums.

**Offener Punkt:** In 6 Monaten mit Konzert steht `attendance = 0` statt leer: Springsteen 2023-09 und 2025-07, Sheeran 2023-01, 2023-04, 2024-05 und 2025-03. Ursache ist wahrscheinlich, dass `sum()` über lauter fehlende Werte 0 ergibt (`min_count=1` fehlt). Betrifft auch die Zenodo-Version 1.0.

**Erkenntnisse aus der Diskussion:** Unsere Antworten stehen bei allen vier Fragen im Dokument. `validate`, `indicator=True` und die Match-Rate-Tabelle decken sich mit dem, was andere Teams als Kontrolle nutzen. Als offenen Punkt nehmen wir die 6 Monate mit `attendance = 0` mit (siehe unten).

**Ideen anderer Teams:**
- Jede Quelle prüft vor dem Join mit `assert`, dass der Schlüssel eindeutig ist. Bei Eurostat war Gebiet + Jahr allein nicht eindeutig, erst mit Kennzahl.
- Nicht passende Zeilen vor dem Export als Kontrolle ausgeben.
- Fehlende Teilquellen später per Left Join ergänzen, Lücken bleiben leer.
- Einheiten angleichen (Tickets in Millionen gegen Personen) und den Stichtag angleichen (31.12. statt Jahresmittel).
- Ein Team mit Filmdaten nutzt die IMDb-ID als fast überall vorhandenen Schlüssel.

## Tisch E · Datensatz (Tanja, Runde 1 · Melissa, Runde 3)

**Was wir gezeigt haben:** Melissa zeigte in Runde 3 die Zenodo-Seite, das Data Dictionary und den Abschnitt Lizenzen im README. Am Tisch wurde auf Englisch gesprochen.
- Eine Zeile ist ein Monat eines Künstlers: 540 Zeilen, 24 Spalten, 01/2017 bis 12/2025, 5 Künstler.
- Drin sind Wikipedia-Aufrufe, Medienberichte (GDELT), Konzerte und Preisindizes (Destatis, Eurostat).
- Ein Notebook baut alles von den Rohdaten bis zur fertigen CSV.

**Zahl:** 540 Zeilen × 24 Spalten.

**Problem:** Die Lizenz. Die Tourdaten stehen unter CC BY-SA, deshalb steht der ganze Datensatz unter CC BY-SA 4.0.

**Fragen des Hosts:** Was kann man mit dem Datensatz machen, und lässt er sich auch außerhalb des Zeitraums nutzen? Antwort: Man kann Aufmerksamkeit, Medienberichte und Preise über die Zeit und zwischen den Künstlern vergleichen. Die Datei selbst deckt nur 2017–2025 ab, aber mit den Download-Skripten in `src/` und dem Notebook lässt sie sich für einen anderen Zeitraum neu bauen (Destatis braucht einen kostenlosen Token, die GDELT-Abfrage in BigQuery ist groß).

**Unsere Antworten im geteilten Dokument:**
- *Eine Zeile?* Ein Monat eines Künstlers, 540 × 24, 01/2017–12/2025.
- *Nur mit README und Data Dictionary nutzbar?* Ja, das README nennt alle Quellen mit Anbieter, Datum und Lizenz, und das Data Dictionary erklärt alle 24 Spalten. Zenodo verlinkt auf das Repository.
- *Lizenz?* CC BY-SA 4.0 wegen ShareAlike der Wikipedia-Tourdaten. Die übrigen Quellen (CC0, CC BY 4.0, Datenlizenz Deutschland 2.0) erlauben das.
- *Forschungsfragen und Grenzen?* Der Datensatz zeigt Zusammenhänge, keine Ursachen. Grenzen: GDELT-Ausfall im Juni 2025, `attendance = 0` statt leer in einigen Monaten, nur 5 Künstler in Deutschland.

**Feedback des Hosts (Notizen im geteilten Dokument):** Mehrere deutsche Quellen, Frage nach dem Zusammenhang zwischen Veranstaltungspreisen und Medienaufmerksamkeit, ausführliches README zum Scraping und zu den Daten, Veröffentlichung auf Zenodo und dadurch zitierbar.

**Ideen anderer Teams:**
- Allgemeiner Hinweis des Hosts: Obwohl der Kurs auf Deutsch ist, wird ein README auf Englisch empfohlen, damit der Datensatz für mehr Menschen zugänglich ist.
- Klar dokumentieren, wie man den Datensatz erweitert und neu erzeugt, inklusive Code und Lizenzgrenzen.
- Ein Team mit Filmdaten nutzt private Quellen und gibt sie nur über einen Zugang („gateway“) weiter.
- Ein Team zu Mietpreisen hatte eine Quelle mit unklarer Lizenz.
- Typische Anwendungen solcher Datensätze laut Tisch: Prognosen, explorative Analyse (EDA) und Entwicklung über die Zeit.

## Harvest

*Muster*
- Tisch E: Die meisten Datensätze kombinieren mehrere öffentliche Quellen und zeigen eine Entwicklung über die Zeit.
- Tisch A: Die strengste Quelle bestimmt, was man veröffentlichen darf, z. B. "nicht kommerziell" oder gar keine offene Lizenz.
- Tisch B: Scraper sollen laut scheitern. Einige Teams brechen mit einer eigenen, verständlichen Fehlermeldung ab, wenn kein Artikel, keine passende Tabelle oder keine Datensätze gefunden werden.

*Lösungen*
- Tisch E: Auch wenn der Kurs auf Deutsch ist, sollten README und Repository auf Englisch sein, damit mehr Menschen den Datensatz nutzen können.
- Tisch A: Für jede Quelle Lizenz und Bedingungen einzeln notieren und den Datensatz unter die strengste Lizenz stellen. Bei uns stehen alle fünf Lizenzen im README, der Datensatz steht wegen ShareAlike unter CC BY-SA 4.0.
- Tisch B: Idee: Scraper stoppen, wenn sich die Zahl der Tabellen auf einer Seite ändert.

*Offene Fragen*
- Tisch E: Wie veröffentlicht man einen Datensatz, wenn Quellen privat sind (ein Team gibt Filmdaten nur über einen Zugang weiter) oder die Lizenz unklar ist?
- Tisch A: Bleibt der Datensatz reproduzierbar, wenn Quellen Zugänge brauchen (Destatis-Token, Google-Konto für GDELT) oder sich APIs ändern?
- Tisch B: Wie halten wir gescrapte Daten aktuell? Kommen auf Wikipedia neue Konzerte dazu, schlägt unsere Prüfung an, und die erwarteten Zahlen müssen bisher von Hand angepasst werden (EXPECTED_SHOWS).


## Nächste Schritte (Vorschläge aus B, C, D)

- [ ] #__ `attendance` bei Monaten ohne bekannte Besucherzahl leer statt 0 (`sum(min_count=1)`), `dataset.csv` neu erzeugen, Zenodo-Version 1.1
- [x] `data/raw/provenance.csv` (Revisions-IDs) sichtbar machen: erledigt, Tabelle "Seitenversionen" im README (#35)
- [x] Quellenangabe „The Mayhem Ball“ → „The Art of Personal Chaos“: erledigt im README (#35)
- [x] Retry im Scraper mit wachsenden Pausen: schon in `fetch()` (3 Versuche, 30/60/90 s)
- [ ] #__ Scraper bricht ab, wenn sich die Zahl der Tabellen pro Seite ändert (Idee aus Tisch B)
- [ ] #__ Bereinigungsregeln aller Quellen gesammelt in einer Markdown-Datei (Idee aus Tisch C)
- [ ] #__ README auf Englisch übersetzen oder eine englische Kurzfassung ergänzen (Hinweis aus Tisch E)
- [ ] #__ Im README beschreiben, wie man den Datensatz neu erzeugt und erweitert, inklusive Lizenzgrenzen (Idee aus Tisch E)
- [ ] #__ Im README beschreiben, wie man die erwarteten Konzertzahlen (`EXPECTED_SHOWS` in `clean_tours.py`) anpasst, wenn Wikipedia neue Konzerte ergänzt (Tisch B)
