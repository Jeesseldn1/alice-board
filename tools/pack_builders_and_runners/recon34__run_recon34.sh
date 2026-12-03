#!/data/data/com.termux/files/usr/bin/bash
# recon34 runner — two locks off (G35, G23, G25). Prints name + total/hit lines only. No seeds.
# Usage: bash recon34/run_recon34.sh
set -e
cd "$(dirname "$0")/.."
OUT=recon34/run_recon34.out
: > "$OUT"
run_one() {
  local f="$1"
  local label="RECON34_$(echo "$f" | sed 's|^recon34/||;s|/|_|g;s|\.txt$||')"
  echo "== $f" | tee -a "$OUT"
  python3 hunt.py solvefile "$f" --fast --path "m/84'/0'/0'/0/0" --gap 1 \
    --password-file "$HOME/.huntpw" --label "$label" 2>&1 \
    | grep -E "total combinations|hits:" | tee -a "$OUT"
}
shopt -s nullglob
# cheapest first
for f in \
  recon34/g35/*.txt \
  recon34/g23/*.txt \
  recon34/g25/*.txt
 do
  run_one "$f"
done
echo ALLDONE | tee -a "$OUT"
