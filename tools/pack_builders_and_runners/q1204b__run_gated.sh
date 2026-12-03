#!/bin/bash
# Q3 credits-OUT then Q3 reserve-21, hunt.py solvefile --fast (clue-9 gate, then derive on survivors). Stop on error.
set -u
Q=/workspace/noizat-hunt/q1204b; cd $Q
OUT=$Q/run_gated.out
ts(){ TZ=Asia/Singapore date '+%F %T SGT'; }
echo "start $(ts)" >> $OUT
for d in q3out q3res; do
  N=$(ls $d/*.txt | wc -l); i=0; tot=0; gh=0
  echo "== $d start $(ts) files=$N" >> $OUT
  for f in $(ls $d/*.txt | sort); do
    i=$((i+1)); L="Q1204B_$(basename $f .txt)"
    if grep -qF "\"label\": \"$L\"" searches.log 2>/dev/null; then continue; fi
    [ -f FOUND_SECRET.txt ] && { echo "STOP: FOUND_SECRET present" >> $OUT; exit 0; }
    python3 hunt.py solvefile "$f" --fast --path "m/84'/0'/0'/0/0" --gap 1 --label "$L" > last.log 2>&1
    rc=$?
    if [ $rc -ne 0 ] || grep -q Traceback last.log; then
      echo "ERROR rc=$rc on $L" >> $OUT
      grep -vE "HIT |KEEP THIS|ADDRESS MATCH" last.log | tail -8 >> $OUT
      exit 1
    fi
    c=$(sed -n 's/total combinations: //p' last.log)
    h=$(sed -n 's/^finished. hits: \([0-9]*\).*/\1/p' last.log)
    [ -n "$c" ] && [ -n "$h" ] || { echo "ERROR no totals for $L" >> $OUT; cat last.log >> $OUT; exit 1; }
    tot=$((tot+c)); gh=$((gh+h))
    if [ "$h" -gt 0 ]; then echo "$L gate-survivors=$h (derived)" >> $OUT; fi
    if [ -f FOUND_SECRET.txt ]; then echo "HIT $L" >> $OUT; exit 0; fi
    printf "\r$d %d/%d combos=%d gate=%d" $i $N $tot $gh > progress.txt
  done
  echo "== $d end $(ts) combos_run=$tot gate_survivors=$gh" >> $OUT
done
echo "ALLDONE $(ts)" >> $OUT
