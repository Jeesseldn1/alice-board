#!/bin/bash
set -e
cd /workspace/noizat-hunt
PROG=nogate_c/ng1_progress.txt
log(){ echo "$(date '+%Y-%m-%d %H:%M:%S') $*" | tee -a "$PROG"; }
log "resout_gated start"
for f in q1204/res_out/*.txt; do
  lab="GATE_resout_$(basename "$f" .txt)"
  python3 hunt.py solvefile "$f" --fast --path "m/84'/0'/0'/0/0" --gap 1 --label "$lab" < /dev/null > "nogate_c/last_resout.log" 2>&1
  rc=$?
  hits=$(sed -n 's/^finished\. hits: \([0-9]*\).*/\1/p' nogate_c/last_resout.log)
  tot=$(sed -n 's/^total combinations: //p' nogate_c/last_resout.log)
  if [ $rc -ne 0 ] || [ -z "$hits" ]; then log "ERROR $lab rc=$rc"; tail -20 nogate_c/last_resout.log; exit 1; fi
  if grep -q 'ADDRESS MATCH' nogate_c/last_resout.log; then log "HIT $lab"; fi
  log "$lab tot=$tot hits=$hits rc=0"
done
log "resout_gated ALLDONE"
