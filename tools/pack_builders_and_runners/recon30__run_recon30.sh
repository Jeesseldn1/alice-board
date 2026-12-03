#!/data/data/com.termux/files/usr/bin/bash
# recon30 runner — LOOSE+later single swaps + word17 ±1. Prints name + hit count only. No seeds.
# Usage: bash recon30/run_recon30.sh
set -e
cd "$(dirname "$0")/.."
OUT=recon30/run_recon30.out
: > "$OUT"
run_one() {
  local f="$1"
  local label="RECON30_$(basename "$f" .txt)"
  echo "== $f" | tee -a "$OUT"
  python3 hunt.py solvefile "$f" --fast --path "m/84'/0'/0'/0/0" --gap 1 \
    --password-file "$HOME/.huntpw" --label "$label" 2>&1 \
    | grep -E "total combinations|hits:" | tee -a "$OUT"
}
shopt -s nullglob
for f in \
  recon30/a1_p41_for_p37_std.txt \
  recon30/a2_p41_for_p151_std.txt \
  recon30/a3_p95_for_p151_std.txt \
  recon30/a4_p95_for_p37_std.txt \
  recon30/a5_p41_drop_p17_std.txt \
  recon30/a6_p95_drop_p17_std.txt \
  recon30/a1_p41_for_p37_y4.txt \
  recon30/a2_p41_for_p151_y4.txt \
  recon30/a3_p95_for_p151_y4.txt \
  recon30/b1_w17_offby1_std.txt \
  recon30/c1_g1_user_w17_std.txt
 do
  run_one "$f"
done
echo ALLDONE | tee -a "$OUT"
