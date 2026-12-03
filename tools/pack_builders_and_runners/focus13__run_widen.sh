#!/bin/bash
# usage: run_widen.sh <dir> <outname>
MAIN=/workspace/noizat-hunt; W=$MAIN/focus13; D=$1; OUT=$MAIN/$2
cd "$W" || exit 1
found() { ls "$W"/FOUND_SECRET* "$MAIN"/FOUND_SECRET* "$MAIN"/box8/FOUND_SECRET* >/dev/null 2>&1; }
: > "$OUT"
[ "$(sha256sum hunt.py | cut -c1-16)" = "8ca1a7da2995e940" ] || { echo "STOP: not production hunt.py" >> "$OUT"; exit 1; }
found && { echo "FOUND_SECRET already present - not starting" >> "$OUT"; exit 0; }
echo "start $(TZ=Asia/Singapore date '+%F %T SGT')  templates: $(ls $D | wc -l)" >> "$OUT"
for f in $D/*.txt; do
  found && { echo "STOP: hit file present" >> "$OUT"; break; }
  echo "== $f" >> "$OUT"
  python3 hunt.py solvefile "$f" --fast --path "m/84'/0'/0'/0/0" --gap 1 --label "focus13_$(basename $f .txt)" > last_run.log 2>&1
  rc=$?
  grep -E "total combinations|hits:|ADDRESS MATCH|WARNING|Error|more than|saved" last_run.log >> "$OUT"
  grep -q Traceback last_run.log && { echo "STOP: crash rc=$rc on $f" >> "$OUT"; break; }
done
found && echo "HIT FILE(S) PRESENT" >> "$OUT"
echo "end $(TZ=Asia/Singapore date '+%F %T SGT')" >> "$OUT"; echo ALLDONE >> "$OUT"
