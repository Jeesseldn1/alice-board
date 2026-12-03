#!/data/data/com.termux/files/usr/bin/bash
# G25 runner — prints only template name + hit count. No seed phrases.
# Usage: bash g25/run_g25.sh [t1|t2|t4|t5|t6|t7|all]
set -e
cd "$(dirname "$0")/.."
OUT=g25/run_g25.out
: > "$OUT"
TESTS=${1:-all}
run_one() {
  local f="$1"
  local label="G25_$(echo "$f" | sed 's|g25/||;s|/|_|g;s|\.txt||')"
  echo "== $f" | tee -a "$OUT"
  python3 hunt.py solvefile "$f" --fast --path "m/84'/0'/0'/0/0" --gap 1 \
    --password-file "$HOME/.huntpw" --label "$label" 2>&1 \
    | grep -E "total combinations|hits:" | tee -a "$OUT"
}
shopt -s nullglob
if [ "$TESTS" = "all" ]; then
  ORDER=(t1 t4 t2 t5 t7 t6)
else
  ORDER=("$TESTS")
fi
for t in "${ORDER[@]}"; do
  echo "### $t" | tee -a "$OUT"
  for f in g25/$t/*.txt; do
    run_one "$f"
  done
done
echo ALLDONE | tee -a "$OUT"
