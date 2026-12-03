#!/data/data/com.termux/files/usr/bin/bash
# G26-a runner — prints only template name + hit count. No seed phrases.
# Usage: bash g26a/run_g26a.sh [ss|sw|ww|hm|all]
set -e
cd "$(dirname "$0")/.."
OUT=g26a/run_g26a.out
: > "$OUT"
TESTS=${1:-all}
run_one() {
  local f="$1"
  local label="G26A_$(echo "$f" | sed 's|g26a/||;s|/|_|g;s|\.txt||')"
  echo "== $f" | tee -a "$OUT"
  python3 hunt.py solvefile "$f" --fast --path "m/84'/0'/0'/0/0" --gap 1 \
    --password-file "$HOME/.huntpw" --label "$label" 2>&1 \
    | grep -E "total combinations|hits:" | tee -a "$OUT"
}
shopt -s nullglob
if [ "$TESTS" = "all" ]; then
  ORDER=(ss sw ww hm)
else
  ORDER=("$TESTS")
fi
for t in "${ORDER[@]}"; do
  echo "### $t" | tee -a "$OUT"
  for f in g26a/$t/*.txt; do
    run_one "$f"
  done
done
echo ALLDONE | tee -a "$OUT"
