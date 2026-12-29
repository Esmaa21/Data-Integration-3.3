# KI-Nutzung im Gruppenprojekt

Dieses Dokument protokolliert, wo wir im Gruppenprojekt KI-Tools (Chatbots, Coding-Agents) genutzt haben.
Grundlage sind die Regeln des Kurses ([Folien Lab 1, „Generative AI in this course“](https://github.com/breuert/data-integration)):
selbst versuchen, Tool/Modell/Prompt/Output dokumentieren, festhalten was übernommen, geändert oder verworfen wurde und wie es geprüft wurde. Jedes Teammitglied muss jede übernommene Zeile erklären können.

KI-Nutzung in den einzelnen Labs steht in den `AI_USAGE.md` der persönlichen Lab-Repositories.

Jede Person trägt ihre eigene KI-Nutzung selbst ein. Angaben über andere Personen machen wir nicht.

## Übersicht

| Person | Verwendete Tools (Modell) | Bereiche im Projekt |
| --- | --- | --- |
| [Melissa](#melissa) | Claude (Anthropic), eingestelltes Modell `claude-opus-5-5`, als Hauptwerkzeug; ChatGPT (OpenAI), Modellversion nicht bekannt, zur Gegenprüfung | GDELT; README (gemeinsam mit Idman) |
| [Idman](#idman) | Claude (Anthropic), eingestelltes Modell `claude-opus-5-5`, mit der Browser-Erweiterung Claude in Chrome | Wikimedia Pageviews; Künstlerliste; GDELT-Monatswerte und Excel-Arbeitstabelle; README (gemeinsam mit Melissa) |
| [Tanja](#tanja)| Claude (Anthropic), eingestelltes Modell `claude-sonnet-5-5`; ChatGPT (OpenAI), Modell GPT-6, als unterstützendes Werkzeug zur Recherche, Informationssuche und zum Brainstorming | Destatis |
| Esma | Claude (Anthropic), eingestelltes Modell `claude-sonnet-5-` | Repository; Wikipedia-Tourtabellen (optional, noch nicht als Datengrundlage beschlossen) |
| [Muhammed Salih](#muhammed-salih) | ChatGPT (OpenAI), Modell GPT-6 | Task 7: Wikipedia-Tourseiten und Source Check

**Arbeitsweise Melissa:** Claude hat Abfragen, Prüfungen und Texte vorgeschlagen. Ich habe Claudes Vorschläge und Ergebnisse teilweise mit ChatGPT auf Plausibilität und mögliche Fehler gegengeprüft. Alle BigQuery-Abfragen habe ich selbst ausgeführt und die Ergebnisse exportiert.

**Arbeitsweise Idman:** Claude hat Daten abgerufen, Abfragen und Skripte geschrieben und Texte vorgeschlagen. Mit meiner Zustimmung hat Claude dafür über die Chrome-Erweiterung in meinem Browser gearbeitet (Wikimedia-API, BigQuery-Sandbox in meinem Projekt, GitHub). Passwörter hat Claude nicht eingegeben. Die Entscheidungen (Künstler, Methode, was ins Repository kommt) habe ich getroffen. Vor dem Hochladen habe ich mir die Änderungen zeigen lassen.

**Arbeitsweise Tanja:** Claude hat Code, Prüfungen und Texte vorgeschlagen und mir die Schritte erklärt. Die Skripte habe ich selbst lokal ausgeführt und die Ergebnisse kontrolliert, die Destatis-Werte zusätzlich in Excel nachgerechnet. Was übernommen, geändert oder verworfen wurde, habe ich entschieden.

## Einträge

<!-- Vorlage für neue Einträge:
### TT.MM.JJJJ · Aufgabe · Person
- **Tool und Modell:**
- **Prompt:** (wörtlich oder sinngemäß, kennzeichnen)
- **Output:** (kurz: was hat die KI geliefert?)
- **Betroffene Dateien:**
- **Übernommen, geändert, verworfen:**
- **Wie geprüft:**
-->
## Melissa

### 09.11.2026 · GDELT: Kandidatensuche weltweit · Melissa
- **Tool und Modell:** Claude (Anthropic), eingestelltes Modell `claude-opus-5-5`
- **Prompt (wörtlich, Auszug):** „Ich möchte die fünf Künstler für unser Data-Integration-Projekt nicht willkürlich auswählen.“
- **Output:** BigQuery-Abfrage (Stichprobe: 15. jedes Monats 2017–2025), Auswertung der Ergebnisse, Vorschlag von fünf Künstlern
- **Betroffene Dateien:** Melissas Lab-Repo `data/gdelt_kandidaten_stichprobe_2017-2025.sql/.csv`
- **Übernommen, geändert, verworfen:** Einzelheiten in Melissas Lab-Repo `AI_USAGE.md` (Eintrag 09.11.2026). Die weltweite Methode wurde später durch eine Suche nur in deutschen Quellen ersetzt (nächster Eintrag)
- **Wie geprüft:** Abfrage selbst in BigQuery ausgeführt (Dry Run 25,22 GB)

### 09.11.2026 · GDELT: Deutschland-Filter und Kandidatensuche Deutschland · Melissa
- **Tool und Modell:** Claude (Anthropic), eingestelltes Modell `claude-opus-5-5`; ChatGPT (OpenAI), Modellversion nicht bekannt, zur Gegenprüfung
- **Prompt (wörtlich, Auszug):** „Ich möchte meine gesamte GDELT-Datenerhebung für unser Gruppenprojekt DIS 3.3 methodisch korrigieren und neu aufsetzen.“
- **Output:** Prüfabfragen (Sprachcode, Domain-Endungen, Quellen ohne .de), Zuordnung von 6 deutschen Medien ohne .de, Methodentest Persons vs. URL/Titel, neue Kandidatensuche mit Deutschland-Filter
- **Betroffene Dateien:** Melissas Lab-Repo `data/gdelt_pruefungen_deutschland_2017-2025.sql`, `data/pruefung_1…3_*.csv`, `data/gdelt_kandidaten_stichprobe_deutschland_*.sql/.csv`
- **Übernommen, geändert, verworfen:** Die Entscheidung, nur deutsche Quellen zu verwenden, habe ich vorgegeben. Den SQL-Text hat Claude geschrieben. Ich habe ihn in BigQuery ausgeführt und anschließend von Claude prüfen lassen, ob die ursprünglichen Abfragen und die Tabellenstruktur nicht unnötig verändert wurden. Verworfen wurde die Namenssuche über das Feld Persons (Ergebnis des Methodentests). Idman und ich hatten zwei verschiedene Abfragen. Wir haben uns gemeinsam für meine entschieden
- **Wie geprüft:** Alle Abfragen selbst in BigQuery ausgeführt, Ergebnisse kontrolliert. Die 6 Medien ohne .de hat Claude anhand der Domainnamen zugeordnet. Zusätzlich habe ich die Zuordnung in einem separaten Chat KI-gestützt geprüft. Eine vollständige eigene Prüfung aller Impressen liegt nicht vor

### 09.11.2026 · Qualitätsprüfung gdelt_articles.sql/.csv und Konzertpreise_Aufmerksamkeit.xlsx · Melissa
- **Tool und Modell:** Claude (Anthropic), eingestelltes Modell `claude-opus-5-5`; ChatGPT (OpenAI), Modellversion nicht bekannt, für die Zweitprüfung
- **Prompt (wörtlich, Auszug):** „Ich möchte, dass du eine vollständige Qualitätskontrolle unserer aktuellen GDELT-Auswertung und der zusammengeführten Projektdaten durchführst.“
- **Output:** Prüfbericht (Bewertung C, noch nicht auswertungsbereit): Die CSV enthält 18 Nullmonate, die die SQL nicht erzeugt; Zeitraum bis 01/2026; fehlende Normierung; Ausreißer
- **Übernommen, geändert, verworfen:** Befunde übernommen. Daraus sind die SQL-Entwürfe im nächsten Eintrag entstanden. Die Dateien selbst wurden nicht verändert
- **Wie geprüft:** ChatGPT hat Claudes Prüfung mit den Originaldateien abgeglichen und die Hauptbefunde und die Bewertung C bestätigt

### 09.11.2026 · SQL-Entwürfe für Monatswerte Deutschland (Entwurf 1–3) · Melissa
- **Tool und Modell:** Claude (Anthropic), eingestelltes Modell `claude-opus-5-5`
- **Prompt (sinngemäß):** Bitte den neuen SQL-Entwurf noch einmal anhand von drei Punkten prüfen (Juli 2025, Dokumentation der URL-Bereinigung, mehrfach verwendete Zwischenschritte)
- **Output:** drei Entwurfsfassungen (Kalender mit Nullmonaten, Normierung, URL-Bereinigung, Ausfallmarkierung, nur einmal referenzierte Zwischenschritte)
- **Übernommen, geändert, verworfen:** Noch nicht ausgeführt und noch nicht ins Repository übernommen. Offen ist u. a. die Entscheidung zur Spalte `tage_mit_daten`
- **Wie geprüft:** Laut Claude wurde die Syntax mit einem SQL-Parser geprüft. In BigQuery noch nicht getestet

### 09.11.2026 · Prüfung des Gruppen-Repositorys und README · Melissa
- **Tool und Modell:** Claude (Anthropic), eingestelltes Modell `claude-opus-5-5`
- **Prompt (wörtlich, Auszug):** „Bitte überprüfe das gesamte Gruppenrepository“
- **Output:** Statusbericht zu README, LICENSE und .gitignore, Prüfung der Lizenzangaben, Textvorschläge für die README
- **Übernommen, geändert, verworfen:** In meinem Teil der README habe ich Texte von Claude verwendet. Die README haben Idman und ich gemeinsam bearbeitet. Idman ergänzt ihre KI-Nutzung selbst
- **Wie geprüft:** Ich habe die Inhalte gelesen. Das Repository ist privat, deshalb hat Claude nur die Inhalte geprüft, die ich eingefügt habe

### 09.11.2026 · Entwurf dieser AI_USAGE.md · Melissa
- **Tool und Modell:** Claude (Anthropic), eingestelltes Modell `claude-opus-5-5`
- **Prompt (wörtlich, Auszug):** „Bitte ergänze deine bisherige Projektprüfung um einen eigenen Abschnitt zur KI-Nutzungsdokumentation (AI Usage).“
- **Output:** Aufbau und Text dieser Datei, Abgleich mit den Kursvorgaben
- **Übernommen, geändert, verworfen:** Aufbau übernommen. Meine Einträge habe ich mit eigenen Angaben ergänzt und korrigiert (z. B. Rolle von ChatGPT, Prüfung der Impressen)
- **Wie geprüft:** Claude hat die zitierten Prompts in meinen Chat-Anhängen gesucht. Nicht gefundene Prompts sind als „sinngemäß“ gekennzeichnet

### 09.11.2026 · Aufgabenprüfung für Meilenstein 1 · Melissa
- **Tool und Modell:** Claude (Anthropic), eingestelltes Modell `claude-opus-5-5`
- **Prompt (wörtlich, Auszug):** „Abschließende Aufgabenprüfung – Mein persönlicher Beitrag zum Gruppenprojekt DIS 3.3“
- **Output:** Prüfung meines Lab-Repos (`dataset.md`, README, AI_USAGE.md, GDELT-Dateien) und To-do-Liste bis Meilenstein 1
- **Übernommen, geändert, verworfen:** Die To-do-Liste arbeite ich Schritt für Schritt ab
- **Wie geprüft:** Ich prüfe jeden Schritt einzeln, bevor ich ihn übernehme

### 12.12.2026 · Lab 7, Task 8 · Bereinigung von Quelle C (GDELT) · Melissa

* **Tool und Modell:** Claude (Anthropic), Claude Opus 5.5
* **Prompt (sinngemäß):** Anforderungen von Lab 7 Task 8 für meine Quelle GDELT prüfen, die Ausgangsdatei untersuchen und ein Bereinigungsskript mit Log und mindestens sechs Regeln als `assert` sowie den README-Abschnitt erstellen.
* **Output:** `src/clean_gdelt.py` (6 Schritte mit Zeilenzahlen, 8 Regeln, Test, dass Regel 1 scheitern kann), README-Abschnitt „Quelle C · GDELT“, Umstellung von `notebooks/pipeline.ipynb` auf `data/processed/gdelt_articles.csv`.
* **Betroffene Dateien:** `src/clean_gdelt.py`, `data/processed/gdelt_articles.csv`, `data/processed/gdelt_cleaning_log.csv`, `README.md`, `notebooks/pipeline.ipynb`.
* **Übernommen, geändert, verworfen:** Skript und README-Abschnitt übernommen. Die Wahl zwischen einem neuen BigQuery-Abruf (282 GB) und der vorhandenen Datei habe ich getroffen: Wir nutzen die vorhandene Datei und dokumentieren, dass der Original-Export mit 527 Zeilen nicht mehr vorliegt.
* **Wie geprüft:** Skript auf meinem Mac ausgeführt: alle 8 Regeln bestanden, Regel 1 schlägt beim Test an, die Ausgangsdatei bleibt unverändert. Werte in der bereinigten Tabelle stimmen mit der Ausgangsdatei überein; die Pipeline läuft durch und `dataset.csv` bleibt gleich.

### 12.12.2026 · Lab 8, Task 8 · Forschungsfrage Medienberichte und Wikipedia-Aufrufe · Melissa

* **Tool und Modell:** Claude (Anthropic), Claude Opus 5.5
* **Prompt (sinngemäß):** Eine eigene Forschungsfrage zu meiner Quelle GDELT vorschlagen, die nicht mit Idmans Frage überlappt, mit `groupby()` beantworten und ein erklärendes Diagramm nach der Checkliste aus Task 7 erstellen.
* **Output:** `notebooks/frage_medien_aufrufe.ipynb` (Spearman-Korrelation pro Künstler im selben Monat und mit einem Monat Verzögerung, Antwortsatz mit Zahl, `assert`), Diagramm `figures/medien_aufrufe_korrelation.png` (300 dpi) und `.svg`.
* **Betroffene Dateien:** `notebooks/frage_medien_aufrufe.ipynb`, `figures/medien_aufrufe_korrelation.png`, `figures/medien_aufrufe_korrelation.svg`.
* **Übernommen, geändert, verworfen:** Frage, Auswertung und Diagramm übernommen. Die Frage ist ein Teil von F2 aus unserer Roadmap.
* **Wie geprüft:** Notebook auf meinem Mac mit frischem Kernel ausgeführt, Werte in Tabelle und Antwortsatz verglichen (Median 0,41 bzw. 0,26, n = 108 Monate pro Künstler), Diagramm in der Vorschau geprüft.

### 14.12.2026-15.12.2026 · Match-Rate für jeden Join in der Pipeline (PR #26) · Melissa

* **Tool und Modell:** Claude (Anthropic), Claude Opus 5.5
* **Prompt (sinngemäß):** Für jeden Join in der Pipeline `indicator=True` und die Match-Rate ergänzen (Lab 8, Task 8).
* **Output:** Funktion `join()`, Tabelle mit der Match-Rate, Textzelle mit Erklärung. Claude hat mir den Code erklärt.
* **Betroffene Dateien:** `notebooks/pipeline.ipynb`
* **Übernommen, geändert, verworfen:** Den Code hat Claude geschrieben, ich habe ihn übernommen.
* **Wie geprüft:** Pipeline selbst auf meinem Mac ausgeführt. Idman hat den PR geprüft und freigegeben.

### 17.12.2026 · Zenodo-Upload und DOI im README (PR #36) · Melissa

* **Tool und Modell:** Claude (Anthropic), Claude Opus 5.5
* **Prompt (sinngemäß):** Beim Ausfüllen der Zenodo-Felder und beim Formulieren der Beschreibung helfen.
* **Output:** Vorschläge für Titel, Beschreibung und Keywords.
* **Betroffene Dateien:** Zenodo-Eintrag, `README.md`
* **Übernommen, geändert, verworfen:** Formulierungen übernommen und angepasst.
* **Wie geprüft:** Texte gelesen und geprüft. Den Datensatz habe ich selbst hochgeladen.

### 14.12.2026-19.12.2026 · World Café: Pitches und Protokoll (PR #37) · Melissa

* **Tool und Modell:** Claude (Anthropic), Claude Opus 5.5
* **Prompt (sinngemäß):** Pitches für die Tische vorbereiten und meine Notizen vom World Café für das Protokoll formulieren.
* **Output:** Entwürfe für die Pitches und Formulierungen für das Protokoll.
* **Betroffene Dateien:** `world-cafe.md`
* **Übernommen, geändert, verworfen:** Formulierungen angepasst und darauf geachtet, dass sich nichts mit den Teilen der anderen doppelt.
* **Wie geprüft:** Die Notizen vom World Café stammen von mir. Texte gelesen und geprüft.

### 25.12.2026 · Repo-Prüfung, Issues #39 bis #41 und Hypothesen zu F1 und F2 · Melissa

* **Tool und Modell:** Claude (Anthropic), Claude Opus 5.6
* **Prompt (sinngemäß):** Meinen Arbeitsstand in DIS 3.3 mit allen Anforderungen vergleichen und die offenen Punkte Schritt für Schritt abarbeiten.
* **Output:** Liste offener Punkte, Texte für die Issues #39 bis #41, Formulierung der Hypothesen, Texte für das README (PR #43) und diese Einträge.
* **Betroffene Dateien:** `AI_USAGE.md`, `README.md`, Issues #39, #40, #41
* **Übernommen, geändert, verworfen:** Texte übernommen. Die Vermutungen hinter den Hypothesen stammen von mir, Claude hat sie als H0 und H1 formuliert.
* **Wie geprüft:** Texte vor dem Einfügen gelesen. Die Hypothesen sind ein Vorschlag, die Gruppe entscheidet noch.

### 28.12.2026-29.12.2026 · attendance-Korrektur (PR #45), Zenodo 1.1, Reviews und Diagrammvorschlag · Melissa

* **Tool und Modell:** Claude (Anthropic), Claude Opus 5.6
* **Prompt (sinngemäß):** Issue #39 beheben, Zenodo-Version 1.1 vorbereiten, die PRs #44 und #46 prüfen und ein einfacheres Diagramm zu Idmans Frage erstellen.
* **Output:** Codeänderung in `clean_tours.py` (`sum(min_count=1)`), neu erzeugte Tabellen, Texte für PR, Zenodo und README, Entwürfe für Review-Kommentare und Nachrichten an die Gruppe, einfaches Balkendiagramm als Vorschlag für PR #46.
* **Betroffene Dateien:** `src/clean_tours.py`, `data/processed/shows_monthly.csv`, `data/processed/dataset.csv`, `README.md`, Zenodo-Eintrag 1.1
* **Übernommen, geändert, verworfen:** Codeänderung und Texte übernommen. Die Idee, das Diagramm einfacher zu machen, kam von mir, den Code dafür hat Claude geschrieben.
* **Wie geprüft:** Claude hat verglichen, dass sich nur 6 Werte ändern (0 wird leer), und die Notebooks aus #44 und #46 ausgeführt. Idman hat PR #45 mit allen Rohtabellen geprüft und freigegeben. Die Prüfsumme der hochgeladenen Datei habe ich mit der Datei auf meinem Mac verglichen. Version 1.1 habe ich selbst auf Zenodo veröffentlicht.
  
[↑ Zur Übersicht](#übersicht)

## Idman

### 09.11.2026 · gdelt_articles.sql/.csv und Konzertpreise_Aufmerksamkeit.xlsx erstellt · Idman
- **Tool und Modell:** Claude (Anthropic), eingestelltes Modell `claude-opus-5-5`, mit Claude in Chrome
- **Prompt (sinngemäß):** Eine Excel-Tabelle aufbauen, die Tanjas, Melissas und meine Daten zusammenführt (Tabellen A–E). GDELT-Daten direkt in die Tabelle einfügen. Melissas Dateien mit meiner Version vergleichen und die bessere Methode übernehmen.
- **Output:**
  - Erste GDELT-Abfrage über das Feld `Persons` und `.de`-Domains (294 GB)
  - Vergleich mit Melissas Methode
  - Neue Abfrage nach Melissas Methode für alle Tage 01/2017–01/2026, nur Name in der URL (282 GB statt 734 GB mit Seitentitel)
  - Python-Skript für die Excel-Datei (openpyxl, Formeln für D und Analyse)
- **Betroffene Dateien:** `data/gdelt_articles.sql`, `data/gdelt_articles.csv`, `data/wikimedia_pageviews.csv`, `data/Konzertpreise_Aufmerksamkeit.xlsx`
- **Übernommen, geändert, verworfen:**
  - Die erste Abfrage über `Persons` ist verworfen, weil sie deutsche Artikel stark unterzählt. Übernommen ist Melissas Methode. Helene Fischer habe ich nicht aufgenommen.
  - Die Abfragen hat Claude in meinem BigQuery-Projekt ausgeführt.
  - Monate ohne Treffer liefert die Abfrage nicht. Sie wurden danach per Python-Skript als 0 ergänzt (527 Zeilen aus BigQuery → 545 Zeilen in der CSV).
  - Destatis-Werte stammen aus Tanjas Dateien.
- **Wie geprüft:**
  - Zeilenzahl und Summen je Künstler zwischen BigQuery-Ergebnis und CSV/Excel abgeglichen, sie sind identisch.
  - Die Excel wurde mit LibreOffice neu berechnet: 0 Formelfehler.
  - Danach Qualitätsprüfung durch Melissa (Eintrag oben). Ihre offenen Punkte (Normierung, Auswertung pro Künstler, Ausreißer) stehen in der Roadmap.

### 03.11. und 09.11.2026 · Wikimedia Pageviews und Künstlerliste · Idman
- **Tool und Modell:** Claude (Anthropic), eingestelltes Modell `claude-opus-5-5`, mit Claude in Chrome
- **Prompt (sinngemäß):** Monatliche Seitenaufrufe der deutschsprachigen Wikipedia-Artikel abrufen (zuerst Taylor Swift und Oasis, dann die fünf Künstler). Künstler vorschlagen, die in Melissas und meinen Daten passen, und prüfen, ob sie im Zeitraum in Deutschland Konzerte gegeben haben.
- **Output:**
  - Abruf über die Wikimedia Pageviews API (de.wikipedia, agent=user, monatlich), Umwandlung in CSV per Python
  - Kennzahlen und Entwurf des Datensatzprofils (`labs/01/dataset.md` in meinem Lab-Repo)
  - Recherche der Deutschland-Konzerte mit Quellen
- **Betroffene Dateien:** `data/wikimedia_pageviews.csv`, Tabellenblatt `E_Künstlerliste`, Profil in meinem Lab-Repo
- **Übernommen, geändert, verworfen:**
  - Die Künstler habe ich selbst festgelegt: Taylor Swift, Ed Sheeran, Elton John, Bruce Springsteen, Lady Gaga.
  - Oasis ist verworfen, weil es im Zeitraum keine Konzerte in Deutschland gab.
  - Der zuerst geratene Artikeltitel `Oasis_(Band)` lieferte Nullen statt eines Fehlers. Er wurde durch den richtigen Titel `Oasis` ersetzt.
- **Wie geprüft:**
  - Je Künstler 109 Monate, keine Lücken. Summen nach dem Umwandeln mit den API-Werten abgeglichen.
  - Konzertdaten mit verlinkten Quellen belegt (Spalte „Quelle“ in `E_Künstlerliste`).
  - Offen: der Ausreißer Elton John 04/2021 (Prüfung der Tageswerte).

[↑ Zur Übersicht](#übersicht)

## Tanja

### 08.11.2026-09.11.2026 · Datensatzprofil Verbraucherpreisindex (Tabelle 61111-0004 -> CC13-09421, Flat-CSV) · Tanja
- **Tool und Modell:** Claude (Anthropic), Claude Sonnet 5.5
- **Prompt:** (sinngemäß) Ich habe mein bestehendes Datensatzprofil (Wide-Format) und die Destatis-Datei im Flat-Format hochgeladen und gebeten, das Profil für das neue Format zu aktualisieren. Danach sollte Claude mein FAIR-Review, den Abschnitt zum zweiten Datensatz an das Flat-Format anpassen und die Next steps als Mermaid-Flussdiagramm darstellen.
- **Output:** Claude hat die Flat-CSV mit Python (pandas) ausgewertet (Zeilen, Spalten, Platzhalter `...`, Flags, Min/Max/Mittelwert) und daraus ein neues Profil entworfen. Dazu kamen eine angepasste FAIR-Tabelle und ein Mermaid-Flussdiagramm für die Next steps (zwei parallele Zweige, die in einem Join zusammenlaufen).
- **Betroffene Dateien:** `labs/01/dataset.md` in meinem Lab-Repo.
- **Übernommen, geändert, verworfen:** Übernommen: Berechnungen, Tabellen, Absatz zur Dokumentation, Formulierungen im FAIR-Review, Mermaid-Diagramm. Verworfen: Claudes Bewertung „~“ für R1 (ich habe „✗“ beibehalten, weil die einzelnen Spalten nirgends beschrieben sind).
- **Wie geprüft:** Min/Max/Mittelwert in Excel nachgerechnet (Formeln, z. B. MINIFS, MAXIFS, AVERAGEIFS), Lizenz- und Quellenlinks selbst geöffnet, Werte der Flags und Platzhalter in der Zeichenerklärung von GENESIS nachgelesen.
- *Offen:* Klassifikation der Codes (COICOP oder SEA 2013) noch nicht abschließend geklärt.

### 09.11.2026 · Datensatzprofil Gesamtindex (Tabelle 61111-0002, Flat-CSV) · Tanja
- **Tool und Modell:** Claude (Anthropic), Claude Sonnet 5.5
- **Prompt:** (sinngemäß) Ich habe die zweite Destatis-Datei (Gesamtindex) hochgeladen und gebeten, nach dem Muster meines endgültigen ersten Profils ein Profil zu erstellen. Danach sollte Claude die Next steps als Mermaid-Flussdiagramm darstellen.
- **Output:** Claude hat die Datei mit Python (pandas) ausgewertet: 360 Zeilen und 18 Spalten, je Monat drei Werte (Index, Veränderung zum Vorjahresmonat, Veränderung zum Vormonat), Platzhalter `...` und `-`, Flags. Die beiden Prozentzeilen sind in der Datei nicht gekennzeichnet; Claude hat sie über die Zeilenreihenfolge zugeordnet und durch Nachrechnen aus dem Index bestätigt. Dazu kam ein Mermaid-Flussdiagramm für die Next steps (zwei parallele Zweige, die in einem Join zusammenlaufen).
- **Betroffene Dateien:** `labs/01/dataset_2.md` in meinem Lab-Repo.
- **Übernommen, geändert, verworfen:** Übernommen: Berechnungen, Tabellen, Auffälligkeiten (u. a. die Reihenfolge der drei Werte je Monat) und Mermaid-Diagramm. Geändert: Erklärung des Platzhalters `-`; das FAIR-Review habe ich selbst auf Basis des Reviews für Tabelle 61111-0004 erstellt. Verworfen: Claudes Vorschlag, die Prozentwerte als eigene Spalten `change_yoy_pct` und `change_mom_pct` zu benennen (stattdessen eine Spalte `measure`).
- **Wie geprüft:** Werte in Excel nachgerechnet, Bedeutung von `-` und `...` in der Zeichenerklärung nachgelesen, Links geöffnet.
- *Offen:* R1.3 im FAIR-Review noch zu ergänzen.

### 10.11.2026 · Recherche zu Künstlern, die Deutschland zwischen 2017 und 2025 besucht haben · Tanja
- **Tool und Modell:** ChatGPT (GPT-6)
- **Prompts (wörtlich)**:
    - „when and where (in which German cities) were the shows of Cirque du Soleil between 01.01.2017 - 01.12.2025 in Germany? Provide the links to prove"
    - „and when did Johnny Depp visit Germany during this period of time?"
    - „was there any famous theater actor or actress who was in Germany during this period of time? give me a list as well"
- **Output:**
    - Liste der Cirque-du-Soleil-Tourneen in Deutschland (OVO, TOTEM, CRYSTAL, CORTEO, ALIZÉ) mit Städten, Terminen und Quellenlinks. Dazu die Helene-Fischer-Arena-Touren 2017-2018 und 2023, bei denen Cirque du Soleil die Produktion gestaltet hat, und eine Liste von 14 deutschen Städten
    - Chronologie der Deutschlandbesuche von Johnny Depp (2018, 2020, 2022, 2023) mit Quellen
    - Liste bekannter Theaterschauspieler in Deutschland (John Malkovich, Isabelle Huppert, Ingeborga Dapkūnaitė, Sophie von Kessel) mit Terminen, Orten und Quellen, dazu eine Übersicht nach Jahren
- **Übernommen, geändert, verworfen:** Als Theaterschauspieler habe ich nur John Malkovich übernommen. Die Termine habe ich nicht vollständig übernommen: z.B. Die Liste der Konzerte von Johnny Depp in Deutschland war fehlerhaft und unvollständig. Bei einigen genannten Terminen hat nach meiner Recherche kein Auftritt stattgefunden, und einige Konzerte hat die KI nicht genannt (zum Beispiel Mainz am 30.06.2023 und Oberhausen am 20.06.2023). Diese habe ich selbst ergänzt.
- **Wie geprüft:** Die Termine habe ich selbst durch eine Internetrecherche nachgeprüft.

### 28.11.2026 · Lab 4, Task 8 · Datensatzliste für die beiden Destatis-VPI-Tabellen · Tanja
- **Tool und Modell**: Claude (Anthropic), Claude Sonnet 5.5
- **Prompt:** (sinngemäß) Ich habe meine beiden Datensatzprofile (Tabellen 61111-0002 und 61111-0004) hinzugefügt, die Vorlage unseres gemeinsamen Gruppen-AGENTS.md gezeigt und gebeten, die Informationen zu den Datensätzen entsprechend zu gruppieren. Danach habe ich in Folgeprompts einzelne Zeilen und meine endgültige Fassung prüfen lassen.
- **Output:** Zwei Listen, mehrfach überarbeitet.
- **Betroffene Dateien:** `labs/01/dataset.md` und `labs/01/dataset_2.md` in meinem Lab-Repo.
- **Übernommen, geändert, verworfen:** Übernommen: Aufbau der Einträge nach dem Muster und kleinere Korrekturen (Listenstrich, einheitliche Gedankenstriche. Geändert: Quelle habe ich auf den Tabellenlink gekürzt. Verworfen: die Erklärung der value_q-Flags unter Einheiten; der Hinweis, dass Indexwerte nicht summiert werden dürfen (methodischer Hinweis, keine Falle in den Daten).
- **Wie geprüft:** Alle Zahlen mit meinen Profilen abgeglichen und die CSV geöffnet

### 12.12.2026 · Lab 7, Task 8 · Download und Bereinigung Destatis VPI gesamt (61111-0002) · Tanja
- **Tool und Modell**: Claude (Opus 5.5)
- **Prompt:** (sinngemäß) Hilf mir Schritt für Schritt, die Destatis-Tabelle 61111-0002 herunterzuladen und zu bereinigen, im Stil der Vorlesungsfolien.
- **Output:** `src/get_destatis_vpi_gesamt.sh`, `src/get_destatis_kultur.sh`, `src/clean_vpi_gesamt.py`
- **Accepted:** Abruf über die GENESIS-API mit eigenem Token; Filter CC13-09421 für 61111-0004 (ohne Filter lehnt die API die Tabelle als „zu groß“ ab)
- **Changed:** zwei Download-Skripte statt einem; Code näher an den Vorlesungsfolien; Regel 6 mit Toleranz 0,1
- **Rejected:** Claudes unbelegte Aussage, Destatis berechne die Veränderungsraten aus ungerundeten Werten
- **Checked:** Ergebnis gelöscht und mit einem Befehl neu erzeugt (324 und 108 Zeilen); Regel 6 schlug bei 2022-04 an (6,2 statt 6,3%), Ursache ist eine Rundungsdifferenz; keine Rohdaten in Git

### 12.12.2026-13.12.2026 · Fix für scrape_tours.py (Ed Sheeran) · Tanja
- **Tool und model:** Claude (Opus 5.5)
- **Prompt (sinngemäß):** Passe meinen Teil (Ed Sheeran) im gemeinsamen Scraper an
- **Output:** korrigierter Tourtitel, neue Funktion slug()
- **Accepted:** slug()-Fix (beide Touren bekamen denselben Dateinamen `Tour.html`, deshalb wurde für +−=÷× Tour die Seite von ÷ Tour aus dem Cache gelesen)
- **Changed:** Titel im Code als `−` geschrieben (Minus statt Halbgeviertstrich)
- **Rejected:** Änderung in expand(): die Spalten in 2024 sind nicht verschoben
- **Checked:** 7 Konzerttabellen, 35 Shows in Deutschland, gleich wie meine Prüfung mit pd.read_html

### 13.12.2026 · clean_tours.py mit Ed Sheeran geprüft · Tanja
- **Tool und model:** Claude (Opus 5.5)
- **Prompt:** "Prüfe, ob clean_tours.py für meine Ed-Sheeran-Tabellen funktioniert und für die anderen weiter läuft."
- **Output:** `EXPECTED_SHOWS` für Ed Sheeran, Prüfungen mit pandas
- **Accepted:** `EXPECTED_SHOWS` (÷ Tour 260/7, +−=÷× Tour 182/2), neuer Snapshot in `data/processed/`
- **Checked:** alle Regeln in check() bestanden; 442 Shows, 35 in Deutschland; Taylor Swift und Bruce Springsteen unverändert

### 13.12.2026-15.12.2026 · Lab 8, Task 8 · Forschungsfrage Preise für Kulturveranstaltungen · Tanja
- **Tool und model:** Claude (Opus 5.5)
- **Prompt:** (sinngemäß) Hilf mir, eine Forschungsfrage zu den Destatis-Preisindizes mit pivot_table() zu beantworten und ein Diagramm zu erstellen.
- **Output:** Code und Textentwürfe für `notebooks/frage_kulturpreise.ipynb`, Diagramm `figures/kulturpreisindex_vpi.png` und .svg (PR #29)
- **Accepted:** Jahresmittel mit `pivot_table()`, Vergleich über `realer_index`, Quellenzeile nach Vorgabe von Destatis
- **Changed:** Titel des Diagramms selbst festgelegt, nachdem frühere Entwürfe von anderen falsch oder negativ verstanden wurden; Beschriftungen vereinfacht
- **Rejected:** zusätzliche Tabelle mit Vorjahresveränderungen; verlängerte x-Achse ohne Daten
- **Checked:** assert: 12 Monate pro Jahr; Berechnungen von Claude gegenprüfen lassen; selbst bemerkt, dass Text (20,9%, Jahresmittel) und Diagramm (24,2%, 01.2017 bis 12.2025) verschiedene Vergleiche zeigten, Text danach angepasst

### 15.12.2026-16.12.2026 · scrape_tours.py überarbeitet · Tanja
- **Tool und model:** Claude (Opus 5.5)
- **Prompt:** (sinngemäß) Was sollten wir an unserem gemeinsamen Scraper verbessern? Überprüfe meine Ideen, die auf unseren Vorlesungsfolien basieren.
- **Output:** neue Fassung von `src/scrape_tours.py`, README-Texte
- **Accepted:** Prüfung der robots.txt im Code, neuer Versuch bei 429/503, Abbruch statt Überspringen bei Fehlern
- **Changed:** Kontakt-E-Mail kommt aus `SCRAPER_CONTACT`, ohne Bezug zur TH Köln, damit jede Person den Scraper nutzen kann
- **Rejected:** requests.Session und eine globale robots-Variable (Code unnötig lang); automatisches Löschen alter Tabellen-CSV
- **Checked:** alle 9 Seiten aus dem Cache neu verarbeitet und mit den alten Tabellen verglichen (diff): die Umstellung des Grundgerüsts änderte nichts an den Daten

### 17.12.2026 · Pipeline: Tabelle A aus CSV statt Excel · Tanja
- **Tool und model:** Claude (Opus 5.5)
- **Prompt:** (sinngemäß) Wie ersetze ich in der Pipeline die Excel-Datei durch unsere bereinigten Destatis-CSV? Und: Überarbeite den Abschnitt „Lizenzen“ auf Deutsch.
- **Output:** neue Zelle für Tabelle A in `notebooks/pipeline.ipynb` (PR #34), Entwurf für den Abschnitt „Lizenzen“ (PR #35)
- **Accepted:** Merge mit `validate="one_to_one"` und `indicator=True`; Tabelle mit den Seitenversionen
- **Changed:** Quellen- und Lizenzangaben umformuliert; Eurostat wird mit DOI und Abrufdatum zitiert
- **Rejected:** Claudes erste Angaben zu Eurostat (veralteter Link, CC BY 4.0 fehlte), die richtige Seite habe ich selbst gefunden
- **Checked:** Notebook neu ausgeführt: dataset.csv unverändert, Match-Rate für Destatis 100%

[↑ Zur Übersicht](#übersicht)

## Muhammed Salih

### 28.11.2026 · Task 8 · Projektkonfiguration und Dokumentation · Muhammed Salih
* **Tool und Modell:** ChatGPT (OpenAI), GPT-6
* **Prompt (sinngemäß):** Unterstützung bei der Ergänzung der gemeinsamen `AGENTS.md`. Die vorhandenen Platzhalter sollten durch Informationen zum Setup der Python-Umgebung und zu den benötigten Befehlen ersetzt werden. Zusätzlich sollte eine optionale Datenquelle zum harmonisierten Verbraucherpreisindex (HICP) von Eurostat mit den entsprechenden Informationen zur Quelle, Lizenz und Verwendung dokumentiert werden.
* **Output:**
  * Formulierung des Abschnitts „Setup and commands“ mit Hinweisen zur Python-Umgebung, Jupyter und den benötigten Python-Paketen.
  * Ergänzung von Installationshinweisen und Informationen zum Datenverzeichnis.
  * Dokumentation der optionalen HICP-Datenquelle von Eurostat einschließlich Quellen- und Lizenzhinweisen.
  * Unterstützung bei der Formulierung und Strukturierung der Dokumentation.
* **Betroffene Dateien:** Gemeinsame `AGENTS.md` im Gruppenrepository; zusätzlich persönliche Dokumentation in `labs/04/README.md` und `AI_USAGE.md`.
* **Übernommen, geändert, verworfen:** Die vorgeschlagenen Formulierungen zum Python-Setup und zur HICP-Datenquelle wurden als Grundlage übernommen und in die Projektdatei eingearbeitet. Die inhaltlichen Ergänzungen wurden an die vorhandene Struktur der `AGENTS.md` angepasst.
* **Wie geprüft:** Die Änderungen wurden mit der tatsächlichen Projektdatei im GitHub-Repository abgeglichen. Die ergänzten Angaben zur Python-Umgebung und die Dokumentation der Datenquelle wurden auf Übereinstimmung mit der Projektstruktur überprüft.

### 09.12.2026 · Lab 5, Task 7 · Vorbereitung des Source Checks · Muhammed Salih
* **Tool und Modell:** ChatGPT (OpenAI), GPT-6
* **Prompt (sinngemäß):** Unterstützung bei der Bearbeitung von Task 7 aus Lab 5. Die Aufgabenstellung erklären und gemeinsam eine geeignete Datenquelle für die Untersuchung von Konzerttourneen auswählen.
* **Output:** Zusammenfassung der Anforderungen des Source Checks; Vorschlag zur Dokumentation der Wikipedia-Tourseiten von Taylor Swift, Ed Sheeran, Lady Gaga, Elton John und Bruce Springsteen. Identifikation der benötigten Datenfelder (Konzertdatum, Stadt und Land) und des Untersuchungsziels (Anzahl deutscher Konzerte pro Monat).
* **Betroffene Dateien:** Vorbereitung für `labs/05/SOURCE_CHECK.md`.
* **Übernommen, geändert, verworfen:** Die ausgewählten Wikipedia-Seiten und die vorgeschlagenen Datenfelder wurden für den Source Check übernommen. Die Entscheidung über die verwendeten Tourneen und die Fragestellung wurde im Projektkontext getroffen.
* **Wie geprüft:** Die verlinkten Wikipedia-Seiten wurden auf das Vorhandensein von Tourdaten überprüft. Die Eignung der Tabellen für die spätere Extraktion muss im weiteren Projektverlauf technisch getestet werden.

### 10.12.2026 · Lab 5, Task 7 · Dokumentation des Source Checks · Muhammed Salih
* **Tool und Modell:** ChatGPT (OpenAI), GPT-6
* **Prompt (sinngemäß):** Die Punkte 1 und 2 des Source Checks als fertige Markdown-Abschnitte formulieren und bei der Erstellung der Datei im GitHub-Gruppenrepository unterstützen.
* **Output:** Formulierung der Abschnitte „Source“ und „Data ladder“. Unterstützung bei der Einordnung der Wikipedia-Seiten, der MediaWiki-API und der möglichen Extraktion der HTML-Tabellen mit Python (`pandas.read_html()`).
* **Betroffene Dateien:** `labs/05/SOURCE_CHECK.md` im Gruppenrepository.
* **Übernommen, geändert, verworfen:** Die vorgeschlagenen Formulierungen für die Punkte 1 und 2 wurden als Grundlage übernommen. Die Dateistruktur und der Speicherort wurden anhand der Aufgabenstellung ausgerichtet.
* **Wie geprüft:** Die neun Wikipedia-Quellen und die benötigten Datenfelder wurden mit dem Projektvorhaben abgeglichen. Die technische Extraktion der Tabellen wurde noch nicht durchgeführt. Die API-Einordnung muss vor der endgültigen Abgabe gegebenenfalls praktisch überprüft werden.

[↑ Zur Übersicht](#übersicht)
