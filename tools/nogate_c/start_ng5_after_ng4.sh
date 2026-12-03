#!/bin/bash
set -u
cd /workspace/noizat-hunt
PROG=nogate_c/ng1_progress.txt
log() { printf '%s %s\n' "$(date '+%Y-%m-%d %H:%M:%S')" "$*" | tee -a "$PROG"; }
NG4_PID=524604
if kill -0 "$NG4_PID" 2>/dev/null; then
  while kill -0 "$NG4_PID" 2>/dev/null; do sleep 15; done
fi
# Wait for any leftover nogate_c child from NG4
while pgrep -f '/workspace/noizat-hunt/nogate_c/nogate_c /workspace/noizat-hunt/nogate_c/tmp_ng4.bin' >/dev/null 2>&1; do
  sleep 5
done
if grep -q 'HIT NG4' "$PROG"; then
  log "NG5 not started: NG4 logged a hit"
  exit 0
fi
if [ -f FOUND_SECRET.txt ]; then
  log "NG5 not started: FOUND_SECRET already present"
  exit 0
fi
if ! grep -q 'NG4 ALLDONE' "$PROG"; then
  log "ERROR NG5 not started: NG4 did not log ALLDONE"
  exit 1
fi
exec python3 -u nogate_c/run_ng5.py
