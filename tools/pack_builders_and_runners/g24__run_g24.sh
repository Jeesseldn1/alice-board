: > run_g24.out
for f in g24/t*.txt; do
  echo "== $f" >> run_g24.out
  python3 hunt.py solvefile "$f" --fast --path "m/84'/0'/0'/0/0" --gap 1 --password-file "$HOME/.huntpw" --label "G24_$(basename $f .txt)" 2>&1 | grep -E "total combinations|hits:" >> run_g24.out
done
echo ALLDONE >> run_g24.out
