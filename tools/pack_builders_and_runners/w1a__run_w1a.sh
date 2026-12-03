#!/data/data/com.termux/files/usr/bin/bash
# w1a — risk-A no-gate on W1 set (3840). Uses nogate.py (PBKDF2 address derive, NO clue-9 gate).
# Never prints a phrase. Stop on FOUND_SECRET with label only.
set -e
cd ~ || exit 1
termux-wake-lock 2>/dev/null || true
HUNT=$(find ~ -maxdepth 3 -name hunt.py -not -path '*/.*' 2>/dev/null | head -1)
[ -n "$HUNT" ] || { echo "hunt.py not found under ~"; exit 1; }
DIR=$(dirname "$HUNT")
cd "$DIR"
if [ ! -d w1a ]; then
  f=$(find ~/storage/shared/Download ~/storage/downloads ~/downloads -name 'w1a*.tar.gz' 2>/dev/null | head -1)
  echo "pack: $f"
  [ -n "$f" ] || { echo "w1a.tar.gz not found"; exit 1; }
  tar xzf "$f" -C .
fi
# ensure nogate.py sits next to hunt.py
if [ ! -f "$DIR/nogate.py" ]; then
  cp -f w1a/nogate.py "$DIR/nogate.py"
fi
chmod +x "$DIR/nogate.py" 2>/dev/null || true
grep -o '"label": "W1A_[^"]*"' ~/searches.log 2>/dev/null | sed 's/.*"\(W1A_[^"]*\)"/\1/' | sort -u > ~/done_w1a.txt || true
run_stage() {
  local stage="$1"
  local N i r f rel L
  N=$(find "w1a/$stage" -name '*.txt' | wc -l); i=0; r=0
  for f in $(find "w1a/$stage" -name '*.txt' | sort); do
    i=$((i+1))
    rel=${f#w1a/}
    L="W1A_$(echo "$rel" | sed 's|/|_|g;s|\.txt$||')"
    if ! grep -qxF "$L" ~/done_w1a.txt 2>/dev/null; then
      r=$((r+1))
      python3 "$DIR/nogate.py" "$DIR/$f" --path "m/84'/0'/0'/0/0" --gap 1 --label "$L" >/dev/null 2>&1 || true
      if [ -f ~/FOUND_SECRET.txt ] || [ -f "$DIR/FOUND_SECRET.txt" ]; then echo; echo "HIT in $L"; return 0; fi
    fi
    printf "\rW1A_%s %d/%d (run %d)" "$stage" $i $N $r
  done
  echo
  return 1
}
run_stage core && { echo ALLDONE; exit 0; }
run_stage hedged && { echo ALLDONE; exit 0; }
echo ALLDONE
