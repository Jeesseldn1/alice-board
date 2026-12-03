: > run_print7n.out
for f in print7n/t*.txt; do
  echo "== $f" >> run_print7n.out
  python3 hunt.py solvefile "$f" --fast --path "m/84'/0'/0'/0/0" --gap 1 --label "print7n_$(basename $f .txt)" 2>&1 | grep -E "total combinations|hits:" >> run_print7n.out
done
echo ALLDONE >> run_print7n.out
