#!/data/data/com.termux/files/usr/bin/bash
# recon31 runner — J1 back-cover 13-14 (classic + H1) + remaining LOOSE later-edition 12s.
# Prints name + hit count only. No seeds.
# Usage: bash recon31/run_recon31.sh
set -e
cd "$(dirname "$0")/.."
OUT=recon31/run_recon31.out
: > "$OUT"
run_one() {
  local f="$1"
  local label="RECON31_$(basename "$f" .txt)"
  echo "== $f" | tee -a "$OUT"
  python3 hunt.py solvefile "$f" --fast --path "m/84'/0'/0'/0/0" --gap 1 \
    --password-file "$HOME/.huntpw" --label "$label" 2>&1 \
    | grep -E "total combinations|hits:" | tee -a "$OUT"
}
shopt -s nullglob
for f in \
  recon31/j1_classic_std.txt \
  recon31/j1_h1_r???.txt \
  recon31/l???.txt
 do
  run_one "$f"
done
echo ALLDONE | tee -a "$OUT"
