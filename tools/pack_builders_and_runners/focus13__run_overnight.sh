#!/bin/bash
W=/workspace/noizat-hunt/focus13
MAIN=/workspace/noizat-hunt
OUT=$MAIN/run_overnight.out
LOG=$W/searches.log
cd "$W" || exit 1
found() { ls "$W"/FOUND_SECRET* "$MAIN"/FOUND_SECRET* "$MAIN"/box8/FOUND_SECRET* >/dev/null 2>&1; }
: > "$OUT"
echo "overnight start $(TZ=Asia/Singapore date '+%F %T SGT') templates=$(ls tO | wc -l)" | tee -a "$OUT"
hits_total=0
for f in $(ls tO/*.txt | sort); do
  found && { echo "STOP: hit file present" | tee -a "$OUT"; break; }
  base=$(basename "$f" .txt)
  # nice so print8 keeps priority
  nice -n 15 python3 hunt.py solvefile "$f" --fast --path "m/84'/0'/0'/0/0" --gap 1 --label "overnight_$base" > last_run.log 2>&1
  rc=$?
  comb=$(grep -oP 'total combinations: \K[0-9]+' last_run.log | head -1)
  hits=$(grep -oP 'hits: \K[0-9]+' last_run.log | head -1)
  eng=$(grep -oP 'engine: \K[A-Za-z]+' last_run.log | head -1)
  sec=$(grep -oP '\(([0-9.]+) s' last_run.log | head -1 | tr -dc '0-9.')
  echo "{\"time\":\"$(TZ=Asia/Singapore date '+%F %T')\",\"label\":\"overnight_$base\",\"template\":\"$base.txt\",\"combinations\":${comb:-0},\"engine\":\"${eng:-?}\",\"seconds\":${sec:-0},\"hits\":${hits:-0}}" >> "$LOG"
  echo "$base comb=${comb:-?} hits=${hits:-?} ${sec:-?}s" >> "$OUT"
  grep -q Traceback last_run.log && { echo "STOP crash $base" | tee -a "$OUT"; break; }
  [ "${hits:-0}" != "0" ] && { echo "HIT on $base" | tee -a "$OUT"; hits_total=$((hits_total+1)); }
done
found && echo "HIT FILE(S) PRESENT" | tee -a "$OUT"
echo "overnight end $(TZ=Asia/Singapore date '+%F %T SGT') hit_templates=$hits_total" | tee -a "$OUT"
echo ALLDONE >> "$OUT"
