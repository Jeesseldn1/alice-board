#!/bin/bash
# Project Espior - one command, book file in, search out.
#   ./run_espior.sh /path/to/book.pdf            (or .epub)
#   ./run_espior.sh /path/to/book.pdf --tiny     (only the 4 quickest templates)
#   ./run_espior.sh --everand [--tiny]           (stand-in built from the Everand OCR, for testing)
# Extra trinity options can go in TRINITY_OPTS, e.g. TRINITY_OPTS="--exclude-pages 22,24"
# Stops at the first address match. The phrase is never printed: it goes only to engine/FOUND_SECRET.txt.
set -euo pipefail
cd "$(dirname "$0")"
HERE=$(pwd)
TINY=""; BOOK=""; EVERAND=0
for a in "$@"; do
  case "$a" in
    --tiny) TINY="--tiny" ;;
    --everand) EVERAND=1 ;;
    *) BOOK="$a" ;;
  esac
done
if [ $EVERAND = 1 ]; then
  NAME=everand
  TRINITY_OPTS="${TRINITY_OPTS:---exclude-pages 22,24,25,41,50,67,95,291}"   # 2025-only figures + end-matter table
else
  [ -f "$BOOK" ] || { echo "usage: $0 /path/to/book.pdf|.epub [--tiny]"; exit 1; }
  NAME=$(basename "${BOOK%.*}" | tr -c 'A-Za-z0-9_\n-' '_')
  TRINITY_OPTS="${TRINITY_OPTS:-}"
fi
W="work/$NAME"; mkdir -p "$W/runlogs"
LOG="$HERE/searches.log"
SECRET="$HERE/engine/FOUND_SECRET.txt"
if [ -e "$SECRET" ]; then echo "engine/FOUND_SECRET.txt already exists - a hit was found earlier. Not running."; exit 0; fi

echo "== 1/4 ingest";   if [ $EVERAND = 1 ]; then nice -n 15 python3 ingest.py --everand ../everand --out "$W"; else nice -n 15 python3 ingest.py "$BOOK" --out "$W"; fi
echo "== 2/4 BIP39 words"; nice -n 15 python3 extract_bip39.py "$W"
echo "== 3/4 trinity";  nice -n 15 python3 trinity.py "$W" $TRINITY_OPTS
echo "== 4/4 templates"; nice -n 15 python3 build_templates.py "$W" $TINY

echo "== search (nice 15, stops on a hit; log: espior/searches.log)"
START=$(date +%s); N=0; TOTAL=0
while IFS=$'\t' read -r FILE FAMILY COMBOS NOTE; do
  [ "$FILE" = "file" ] && continue
  if [ -e "$SECRET" ]; then break; fi
  N=$((N+1))
  T0=$(date +%s.%N)
  set +e
  nice -n 15 python3 engine/hunt.py solvefile "$W/templates/$FILE" --fast --path "m/84'/0'/0'/0/0" --gap 1 \
       --label "espior_${NAME}_${FILE%.txt}" > "$W/runlogs/${FILE%.txt}.out" 2>&1
  RC=$?
  set -e
  SECS=$(python3 -c "import time;print(round(time.time()-$T0,1))")
  GOT=$(grep -oE "total combinations: [0-9]+" "$W/runlogs/${FILE%.txt}.out" | grep -oE "[0-9]+" || echo 0)
  HIT=0; { grep -q "ADDRESS MATCH" "$W/runlogs/${FILE%.txt}.out" || [ -e "$SECRET" ]; } && HIT=1
  TOTAL=$((TOTAL+GOT))
  echo "{\"time\":\"$(date '+%F %T %Z')\",\"work\":\"$NAME\",\"template\":\"$FILE\",\"family\":\"$FAMILY\",\"combinations\":$GOT,\"seconds\":$SECS,\"rc\":$RC,\"hit\":$HIT}" >> "$LOG"
  printf "  %-34s %-15s %12s combos %6ss  %s\n" "$FILE" "$FAMILY" "$GOT" "$SECS" "$([ $HIT = 1 ] && echo HIT || echo 0 hits)"
  if [ $HIT = 1 ]; then
    echo; echo "*** HIT: template $FILE  - phrase saved only in espior/engine/FOUND_SECRET.txt (not printed) ***"; exit 0
  fi
  if [ $RC -ne 0 ]; then echo "template $FILE failed (rc $RC), see $W/runlogs/${FILE%.txt}.out"; exit 2; fi
done < "$W/templates/manifest.tsv"
echo "done: $N templates, $TOTAL combinations, $(( $(date +%s) - START ))s, 0 hits"
