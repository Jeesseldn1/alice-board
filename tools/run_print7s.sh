cd /workspace/noizat-hunt
[ -f FOUND_SECRET.txt ] && exit 0
: > run_print7s.out
for f in print7s/a_*.txt print7s/b_*.txt print7s/c_*.txt; do
  [ -f FOUND_SECRET.txt ] && break
  echo "== $f" >> run_print7s.out
  python3 hunt.py solvefile "$f" --fast --path "m/84'/0'/0'/0/0" --gap 1 --label "print7s_$(basename $f .txt)" 2>&1 | grep -E "total combinations|hits:" >> run_print7s.out
done
echo ALLDONE >> run_print7s.out
