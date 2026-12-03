#!/data/data/com.termux/files/usr/bin/bash
# w1 — within-picture rule, names excluded (Computah W1). Counter format. Skip already-logged.
# Stages: core (160) then hedged (3680) = 3840 total. Stop on FOUND_SECRET; never print seed.
set -e
cd ~ || exit 1
termux-wake-lock 2>/dev/null || true
HUNT=$(find ~ -maxdepth 3 -name hunt.py -not -path '*/.*' 2>/dev/null | head -1)
[ -n "$HUNT" ] || { echo "hunt.py not found under ~"; exit 1; }
DIR=$(dirname "$HUNT")
cd "$DIR"
if [ ! -d w1 ]; then
  f=$(find ~/storage/shared/Download ~/storage/downloads ~/downloads -name 'w1*.tar.gz' 2>/dev/null | head -1)
  echo "pack: $f"
  [ -n "$f" ] || { echo "w1.tar.gz not found"; exit 1; }
  tar xzf "$f" -C .
fi
grep -o '"label": "W1_[^"]*"' ~/searches.log 2>/dev/null | sed 's/.*"\(W1_[^"]*\)"/\1/' | sort -u > ~/done_w1.txt || true
run_stage() {
  local stage="$1"
  local N i r f rel L
  N=$(find "w1/$stage" -name '*.txt' | wc -l); i=0; r=0
  for f in $(find "w1/$stage" -name '*.txt' | sort); do
    i=$((i+1))
    rel=${f#w1/}
    L="W1_$(echo "$rel" | sed 's|/|_|g;s|\.txt$||')"
    if ! grep -qxF "$L" ~/done_w1.txt 2>/dev/null; then
      r=$((r+1))
      python3 hunt.py solvefile "$DIR/$f" --fast --path "m/84'/0'/0'/0/0" --gap 1 --password-file "$HOME/.huntpw" --label "$L" >/dev/null 2>&1 || true
      if [ -f ~/FOUND_SECRET.txt ]; then echo; echo "HIT in $L"; return 0; fi
    fi
    printf "\rW1_%s %d/%d (run %d)" "$stage" $i $N $r
  done
  echo
  return 1
}
run_stage core && { echo ALLDONE; grep -c '"address_match": true' ~/searches.log 2>/dev/null || true; ls -l ~/FOUND_SECRET.txt 2>/dev/null || true; exit 0; }
run_stage hedged && { echo ALLDONE; grep -c '"address_match": true' ~/searches.log 2>/dev/null || true; ls -l ~/FOUND_SECRET.txt 2>/dev/null || true; exit 0; }
echo ALLDONE
grep -c '"address_match": true' ~/searches.log 2>/dev/null || true
ls -l ~/FOUND_SECRET.txt 2>/dev/null || true
