#!/data/data/com.termux/files/usr/bin/bash
# forka — soft A0 Fork A pack. Counter, skip-logged, stop on hit (name only). Never print seeds.
set -e
cd ~ || exit 1
termux-wake-lock 2>/dev/null || true
HUNT=$(find ~ -maxdepth 3 -name hunt.py -not -path '*/.*' 2>/dev/null | head -1)
[ -n "$HUNT" ] || { echo "hunt.py not found under ~"; exit 1; }
DIR=$(dirname "$HUNT")
cd "$DIR"
if [ ! -d forka ]; then
  f=$(find ~/storage/shared/Download ~/storage/downloads ~/downloads ~/storage/downloads -name 'forka*.tar.gz' 2>/dev/null | head -1)
  echo "pack: $f"
  [ -n "$f" ] || { echo "forka.tar.gz not found in Downloads"; exit 1; }
  tar xzf "$f" -C .
fi
grep -o '"label": "FORKA_[^"]*"' ~/searches.log 2>/dev/null | sed 's/.*"\(FORKA_[^"]*\)"/\1/' | sort -u > ~/done_forka.txt || true

# Stage order: tiny bonus → classic reserve → classic noreserve → p291 noreserve → p291 reserve
STAGES="w1_gap a0_classic_reserve a0_classic_noreserve a0_p291_noreserve a0_p291_reserve"
# Pre-count total templates for one counter
N=$(find forka/w1_gap forka/a0_classic_reserve forka/a0_classic_noreserve forka/a0_p291_noreserve forka/a0_p291_reserve -name '*.txt' 2>/dev/null | wc -l)
i=0
r=0
for stage in $STAGES; do
  for f in $(find "forka/$stage" -name '*.txt' 2>/dev/null | sort); do
    i=$((i+1))
    rel=${f#forka/}
    L="FORKA_$(echo "$rel" | sed 's|/|_|g;s|\.txt$||')"
    if ! grep -qxF "$L" ~/done_forka.txt 2>/dev/null; then
      r=$((r+1))
      python3 hunt.py solvefile "$DIR/$f" --fast --path "m/84'/0'/0'/0/0" --gap 1 --password-file "$HOME/.huntpw" --label "$L" >/dev/null 2>&1 || true
      if [ -f ~/FOUND_SECRET.txt ]; then
        echo
        echo "HIT in $L"
        echo ALLDONE
        grep -c '"address_match": true' ~/searches.log 2>/dev/null || true
        ls -l ~/FOUND_SECRET.txt 2>/dev/null || true
        exit 0
      fi
    fi
    printf "\rFORKA %d/%d (run %d)" "$i" "$N" "$r"
  done
done
echo
echo ALLDONE
grep -c '"address_match": true' ~/searches.log 2>/dev/null || true
ls -l ~/FOUND_SECRET.txt 2>/dev/null || true
