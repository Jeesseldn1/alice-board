#!/data/data/com.termux/files/usr/bin/bash
# I1 runner — prints only template name + hit count. No seed phrases.
# Usage: bash i1/run_i1.sh 
set -e
cd "$(dirname "$0")/.."
OUT=i1/run_i1.out
: > "$OUT"
TESTS=${1:-all}
run_one() {
  local f="$1"
  local label="I1_$(echo "$f" | sed 's|i1/||;s|/|_|g;s|\.txt||')"
  echo "== $f" | tee -a "$OUT"
  python3 hunt.py solvefile "$f" --fast --path "m/84'/0'/0'/0/0" --gap 1 \
    --password-file "$HOME/.huntpw" --label "$label" 2>&1 \
    | grep -E "total combinations|hits:" | tee -a "$OUT"
}
shopt -s nullglob
for f in i1/*.txt; do run_one "$f"; done
echo ALLDONE | tee -a "$OUT"
