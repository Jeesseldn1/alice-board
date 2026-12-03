: > run_print7z.out
for f in print7z/t*.txt; do
  echo "== $f" >> run_print7z.out
  python3 hunt.py solvefile "$f" --fast --path "m/84'/0'/0'/0/0" --gap 1 --label "print7z_$(basename $f .txt)" 2>&1 | grep -E "total combinations|hits:" >> run_print7z.out
done
echo ALLDONE >> run_print7z.out
