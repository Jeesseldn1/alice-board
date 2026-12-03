#!/bin/bash
# Q2 no-gate full derivation (user t892u approved). 9 files in parallel.
Q=/workspace/noizat-hunt/q1204; cd $Q; OUT=$Q/run_q2.out
echo "start $(TZ=Asia/Singapore date '+%F %T SGT')" >> $OUT
pids=()
for f in q2/*.txt; do
  L="Q1204_$(basename $f .txt)"
  grep -qF "\"label\": \"$L\"" searches.log 2>/dev/null && continue
  ( python3 nogate.py "$f" --label "$L" --path "m/84'/0'/0'/0/{i}" --gap 1 > "q2_$(basename $f .txt).log" 2>&1; echo "$L rc=$?" >> $OUT ) &
  pids+=($!)
done
wait
echo "end $(TZ=Asia/Singapore date '+%F %T SGT')" >> $OUT
