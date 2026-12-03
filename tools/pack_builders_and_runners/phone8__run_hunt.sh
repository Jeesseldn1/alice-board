#!/bin/bash
# print8x phone share (word 17 = pierre): print8n (passion/noble + 13 gap templates), then print8p p09 and p10.
# Needs hunt.py v2 + cryptolib.py + ~/.hunt_pw in ~ . Hits are saved encrypted, never printed.
cd ~ || exit 1
PW=~/.hunt_pw
OUT=run_print8x.out
found() { ls FOUND_SECRET* >/dev/null 2>&1; }      # .enc, .enc.tmp, .txt, _UNENCRYPTED.txt, timestamped
[ -s "$PW" ] || { echo "no password file $PW" >> $OUT; exit 1; }
[ -f cryptolib.py ] || { echo "cryptolib.py missing" >> $OUT; exit 1; }
found && { echo "FOUND_SECRET file already present - not starting" >> $OUT; exit 0; }
echo "start $(date '+%F %T')  templates: $(ls print8x/*.txt | wc -l)" >> $OUT
for f in print8x/*.txt; do
  found && { echo "STOP: hit file present" >> $OUT; break; }
  echo "== $f" >> $OUT
  python hunt.py solvefile "$f" --fast --path "m/84'/0'/0'/0/0" --gap 1 --password-file "$PW" --label "print8x_$(basename $f .txt)" > last_run.log 2>&1
  rc=$?
  grep -E "total combinations|hits:|ADDRESS MATCH|WARNING|Error|more than" last_run.log >> $OUT
  grep -q Traceback last_run.log && { echo "STOP: hunt.py crashed (rc=$rc) on $f - see last_run.log" >> $OUT; break; }
done
found && echo "HIT FILE(S): $(ls FOUND_SECRET*)" >> $OUT
echo "end $(date '+%F %T')" >> $OUT
echo ALLDONE >> $OUT
