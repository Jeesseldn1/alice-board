#!/bin/bash
# print8 box share (word 17 = pierre). Runs in box8/ (own copy of production hunt.py, sha 8ca1a7da...)
# so it never touches the paused print7p files (fastsolve, blocks.bin) in the main folder.
# Order = box8_list.txt (print8v, print8s a_/b_/c_, print8p p01-p08). See split8_manifest.md.
MAIN=/workspace/noizat-hunt
W=$MAIN/box8
OUT=$MAIN/run_print8_box.out
LIST=$MAIN/box8_list.txt
cd "$W" || exit 1
found() { ls "$W"/FOUND_SECRET* "$MAIN"/FOUND_SECRET* >/dev/null 2>&1; }
: > "$OUT"
[ "$(sha256sum hunt.py | cut -c1-16)" = "8ca1a7da2995e940" ] || { echo "STOP: box8/hunt.py is not production 8ca1a7da" >> "$OUT"; exit 1; }
found && { echo "FOUND_SECRET file already present - not starting" >> "$OUT"; echo ALLDONE >> "$OUT"; exit 0; }
echo "start $(date '+%F %T %Z')  templates: $(wc -l < "$LIST")" >> "$OUT"
while read -r rel; do
  [ -n "$rel" ] || continue
  found && { echo "STOP: hit file present" >> "$OUT"; break; }
  f=$MAIN/$rel
  echo "== $rel" >> "$OUT"
  python3 hunt.py solvefile "$f" --fast --path "m/84'/0'/0'/0/0" --gap 1 --label "$(basename $(dirname $f))_$(basename $f .txt)" > last_run.log 2>&1
  rc=$?
  grep -E "total combinations|hits:|ADDRESS MATCH|WARNING|Error|more than|saved" last_run.log >> "$OUT"
  grep -q Traceback last_run.log && { echo "STOP: hunt.py crashed (rc=$rc) on $rel - see box8/last_run.log" >> "$OUT"; break; }
done < "$LIST"
found && echo "HIT FILE(S) PRESENT - check $W and $MAIN for FOUND_SECRET*" >> "$OUT"
echo "end $(date '+%F %T %Z')" >> "$OUT"
echo ALLDONE >> "$OUT"
