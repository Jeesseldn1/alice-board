#!/data/data/com.termux/files/usr/bin/bash
# recon32 runner — A1/A2 clue-10 picture filter x front/back cover 13-14 x standard frame.
# Prints name + total/hit lines only. No seeds.
# Usage: bash recon32/run_recon32.sh
set -e
cd "$(dirname "$0")/.."
OUT=recon32/run_recon32.out
: > "$OUT"
run_one() {
  local f="$1"
  local label="RECON32_$(basename "$f" .txt)"
  echo "== $f" | tee -a "$OUT"
  python3 hunt.py solvefile "$f" --fast --path "m/84'/0'/0'/0/0" --gap 1 \
    --password-file "$HOME/.huntpw" --label "$label" 2>&1 \
    | grep -E "total combinations|hits:" | tee -a "$OUT"
}
shopt -s nullglob
for f in \
  recon32/a2f_*.txt \
  recon32/a2b_*.txt \
  recon32/a1f_*.txt \
  recon32/a1b_*.txt
 do
  run_one "$f"
done
echo ALLDONE | tee -a "$OUT"
