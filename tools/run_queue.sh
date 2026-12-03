cd /workspace/noizat-hunt
while pgrep -f run_print7d.sh >/dev/null; do sleep 60; done
run(){ out=$1; shift; : > $out; for f in "$@"; do echo "== $f" >> $out; python3 hunt.py solvefile "$f" --fast --path "m/84'/0'/0'/0/0" --gap 1 --label "$(basename $(dirname $f))_$(basename $f .txt)" 2>&1 | grep -E "total combinations|hits:" >> $out; [ -f FOUND_SECRET.txt ] && { echo FOUND >> $out; exit 0; }; done; echo ALLDONE >> $out; }
run run_print7v.out print7v/t*.txt
run run_print7p.out print7p/p*.txt
