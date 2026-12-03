cd /workspace/noizat-hunt
for f in print7/t*.txt; do
  echo "== $f" >> run_print7.out
  python3 hunt.py solvefile "$f" --fast --path "m/84'/0'/0'/0/0" --gap 1 --label "print7_$(basename $f .txt)" 2>&1 | grep -E "total combinations|hits:" >> run_print7.out
done
echo ALLDONE >> run_print7.out
