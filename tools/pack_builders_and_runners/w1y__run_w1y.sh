#!/data/data/com.termux/files/usr/bin/bash
# w1y — W1 years-open (3,148,800). Clue-9 gated via hunt.py --fast.
# Year words priority-ordered: vision vitesse vedette vipere utopie vitrine then the rest.
# Never prints a phrase. Stop on FOUND_SECRET with label only.
set -e
cd ~ || exit 1
termux-wake-lock 2>/dev/null || true
HUNT=$(find ~ -maxdepth 3 -name hunt.py -not -path '*/.*' 2>/dev/null | head -1)
[ -n "$HUNT" ] || { echo "hunt.py not found under ~"; exit 1; }
DIR=$(dirname "$HUNT")
cd "$DIR"
if [ ! -d w1y ]; then
  f=$(find ~/storage/shared/Download ~/storage/downloads ~/downloads -name 'w1y*.tar.gz' 2>/dev/null | head -1)
  echo "pack: $f"
  [ -n "$f" ] || { echo "w1y.tar.gz not found"; exit 1; }
  tar xzf "$f" -C .
fi
grep -o '"label": "W1Y_[^"]*"' ~/searches.log 2>/dev/null | sed 's/.*"\(W1Y_[^"]*\)"/\1/' | sort -u > ~/done_w1y.txt || true
run_stage() {
  local stage="$1"
  local N i r f rel L
  N=$(find "w1y/$stage" -name '*.txt' | wc -l); i=0; r=0
  for f in $(find "w1y/$stage" -name '*.txt' | sort); do
    i=$((i+1))
    rel=${f#w1y/}
    L="W1Y_$(echo "$rel" | sed 's|/|_|g;s|\.txt$||')"
    if ! grep -qxF "$L" ~/done_w1y.txt 2>/dev/null; then
      r=$((r+1))
      python3 hunt.py solvefile "$DIR/$f" --fast --path "m/84'/0'/0'/0/0" --gap 1 --password-file "$HOME/.huntpw" --label "$L" >/dev/null 2>&1 || true
      if [ -f ~/FOUND_SECRET.txt ]; then echo; echo "HIT in $L"; return 0; fi
    fi
    printf "\rW1Y_%s %d/%d (run %d)" "$stage" $i $N $r
  done
  echo
  return 1
}
run_stage core && { echo ALLDONE; exit 0; }
run_stage hedged && { echo ALLDONE; exit 0; }
echo ALLDONE
