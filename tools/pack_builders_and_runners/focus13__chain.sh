#!/bin/bash
cd /workspace/noizat-hunt/focus13
nice -n 10 ./run_widen.sh tA run_focus13A.out
nice -n 10 ./run_widen.sh tC run_focus13C.out
if ! grep -q "hits: [1-9]\|HIT FILE\|ADDRESS MATCH\|STOP" ../run_focus13A.out ../run_focus13C.out; then
  nice -n 10 ./run_widen.sh tD run_focus13D.out
else echo "D skipped: A or C not clean" > ../run_focus13D.out; fi
echo CHAINDONE >> ../run_focus13D.out
