cd /workspace/noizat-hunt
: > run_print7d.out
for f in print7d/t*.txt; do
  echo "== $f" >> run_print7d.out
  python3 hunt.py solvefile "$f" --fast --path "m/84'/0'/0'/0/0" --gap 1 --label "print7d_$(basename $f .txt)" 2>&1 | grep -E "total combinations|hits:" >> run_print7d.out
done
echo ALLDONE >> run_print7d.out
