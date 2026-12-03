#!/data/data/com.termux/files/usr/bin/bash
# recon33 runner — one lock off (F3, F4, F2, F5). Prints name + total/hit lines only. No seeds.
# Usage: bash recon33/run_recon33.sh
set -e
cd "$(dirname "$0")/.."
OUT=recon33/run_recon33.out
: > "$OUT"
run_one() {
  local f="$1"
  local label="RECON33_$(echo "$f" | sed 's|^recon33/||;s|/|_|g;s|\.txt$||')"
  echo "== $f" | tee -a "$OUT"
  python3 hunt.py solvefile "$f" --fast --path "m/84'/0'/0'/0/0" --gap 1 \
    --password-file "$HOME/.huntpw" --label "$label" 2>&1 \
    | grep -E "total combinations|hits:" | tee -a "$OUT"
}
shopt -s nullglob
# cheapest first
for f in \
  recon33/f3/*.txt \
  recon33/f4/*.txt \
  recon33/f2/*.txt \
  recon33/f5/*.txt
 do
  run_one "$f"
done
echo ALLDONE | tee -a "$OUT"
