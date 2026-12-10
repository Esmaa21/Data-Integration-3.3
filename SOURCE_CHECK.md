# Source Check – Task 7

## 1. Source

**Quelle:** Wikipedia – Konzerttournee-Seiten verschiedener Künstler.

Wir verwenden folgende neun Wikipedia-Seiten:

**Taylor Swift**
- [Reputation Stadium Tour (2018)](https://en.wikipedia.org/wiki/Reputation_Stadium_Tour)
- [The Eras Tour (2023–2024)](https://en.wikipedia.org/wiki/The_Eras_Tour)

**Ed Sheeran**
- [÷ Tour (2017–2019)](https://en.wikipedia.org/wiki/%C3%B7_Tour)
- [Mathematics Tour (2022–2025)](https://en.wikipedia.org/wiki/Mathematics_Tour)

**Lady Gaga**
- [Joanne World Tour (2017–2018)](https://en.wikipedia.org/wiki/Joanne_World_Tour)
- [The Chromatica Ball (2022)](https://en.wikipedia.org/wiki/The_Chromatica_Ball)
- [The Mayhem Ball (2025–2026)](https://en.wikipedia.org/wiki/Mayhem_Ball)

**Elton John**
- [Farewell Yellow Brick Road (2018–2023)](https://en.wikipedia.org/wiki/Farewell_Yellow_Brick_Road)

**Bruce Springsteen**
- [2023–2025 Tour](https://en.wikipedia.org/wiki/Springsteen_and_E_Street_Band_2023_Tour)

**Benötigte Daten:** Konzertdatum, Stadt und Land aus den jeweiligen Tourdaten-Tabellen. Die Daten werden benötigt, um die Anzahl der Konzerte in Deutschland pro Monat zu ermitteln und miteinander zu vergleichen.

## 2. Data ladder

Es gibt keinen direkten CSV- oder Excel-Download für die benötigten Konzertdaten.

Wikipedia bietet jedoch eine MediaWiki-API, über die Seiteninhalte als HTML oder Wikitext abgerufen werden können. Eine spezielle API, die die Konzertdaten bereits als strukturierte Datensätze bereitstellt, ist nicht vorhanden.

Daher können die Tourdaten über die MediaWiki-API oder direkt aus den HTML-Tabellen der Wikipedia-Seiten extrahiert werden. Für unser Projekt bietet sich die Extraktion der HTML-Tabellen mit Python und `pandas.read_html()` an.

## 3. robots.txt

**Quelle:** https://en.wikipedia.org/robots.txt

Die robots.txt wurde am 10.12.2026 geprüft.

Unter `User-agent: *` sind unter anderem die Pfade `/w/` und `/api/` gesperrt. Die normalen Wikipedia-Artikelseiten unter `/wiki/` sind nicht generell gesperrt. Unsere neun benötigten Tour-Seiten sind daher laut robots.txt zugänglich.

Ein allgemeiner `Crawl-delay` für `User-agent: *` ist nicht angegeben. Trotzdem werden wir die Zugriffe mit angemessenen Pausen durchführen.
