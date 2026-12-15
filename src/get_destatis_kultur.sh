#!/bin/bash
# get_destatis_kultur.sh: downloads Destatis table 61111-0004 (VPI, series CC13-09421) into data/raw/
# Usage: from the repository root: GENESIS_TOKEN=... bash src/get_destatis_kultur.sh
# Data: Verbraucherpreisindex: Deutschland, Monate (Table 61111-0004, series CC13-09421)" by Statistisches Bundesamt (Destatis), Genesis-Online, https://genesis.destatis.de/datenbank/online/statistic/61111/table/61111-0004
# Licence: Datenlizenz Deutschland – Namensnennung – Version 2.0 (dl-de/by-2-0)

URL="https://genesis.destatis.de/genesisWS/rest/2020/data/tablefile"
TARGET="data/raw/61111-0004_de_flat.zip"

# Token is needed (free registration on genesis.destatis.de)
if [ -z "$GENESIS_TOKEN" ]; then echo "Set GENESIS_TOKEN first"; exit 1; fi
# Raw stays raw: never overwrite an existing download
if [ -f "$TARGET" ]; then echo "$TARGET exists, not downloading again"; exit 0; fi

mkdir -p data/raw
curl -fsS -X POST "$URL" \
  -H "username: $GENESIS_TOKEN" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "name=61111-0004" -d "area=all" -d "compress=false" \
  -d "startyear=2017" -d "endyear=2025" \
  -d "format=ffcsv" -d "language=de" \
  -d "classifyingvariable1=CC13A5" -d "classifyingkey1=CC13-09421" \
  -o "$TARGET" || exit 1
chmod a-w "$TARGET"

echo "$(date +"%Y-%m-%d %H:%M:%S") $URL name=61111-0004 CC13A5=CC13-09421 2017-2025 ffcsv $TARGET" >> data/raw/SOURCES.txt