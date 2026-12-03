#!/data/data/com.termux/files/usr/bin/bash
# recon15 runner — Lead D/E launch-membership. Prints name + hit count only. No seeds.
# Usage: bash recon15/run_recon15.sh
set -e
cd "$(dirname "$0")/.."
OUT=recon15/run_recon15.out
: > "$OUT"
run_one() {
  local f="$1"
  local label="RECON15_$(basename "$f" .txt)"
  echo "== $f" | tee -a "$OUT"
  python3 hunt.py solvefile "$f" --fast --path "m/84'/0'/0'/0/0" --gap 1 \
    --password-file "$HOME/.huntpw" --label "$label" 2>&1 \
    | grep -E "total combinations|hits:" | tee -a "$OUT"
}
shopt -s nullglob
for f in recon15/d1_standard.txt recon15/d2_sommaire49.txt recon15/d3_years4.txt \
         recon15/dcap_standard.txt recon15/e1_standard.txt; do
  run_one "$f"
done
echo ALLDONE | tee -a "$OUT"
