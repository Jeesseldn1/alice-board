#!/bin/bash
cd /workspace/noizat-hunt
for x in "p06_t017 print7p_p06_t017_rerun" "p05_t027 recheck_p05_t027_rerun" "p06_t018 print7p_p06_t018_rerun"; do
 set -- $x
 python3 hunt.py solvefile print7p/$1.txt --fast --path "m/84'/0'/0'/0/0" --gap 1 --label "$2" < /dev/null > rerun_f3_$1.log 2>&1
 echo "$2 rc=$? $(grep -E 'total combinations|finished|ERROR|Traceback|ADDRESS' rerun_f3_$1.log | tr '\n' ' ')" >> rerun_f3.out
done
echo DONE >> rerun_f3.out
