#!/data/data/com.termux/files/usr/bin/bash
# recon35 — eye-slip source@p116. Counter format. Skip already-logged labels.
set -e
cd ~ || exit 1
termux-wake-lock 2>/dev/null || true
HUNT=$(find ~ -maxdepth 3 -name hunt.py -not -path '*/.*' 2>/dev/null | head -1)
[ -n "$HUNT" ] || { echo "hunt.py not found"; exit 1; }
DIR=$(dirname "$HUNT")
cd "$DIR"
# unpack if needed
if [ ! -d recon35 ]; then
  f=$(find ~/storage/downloads ~/storage/shared/Download ~/downloads -name 'recon35*.tar.gz' 2>/dev/null | head -1)
  echo "pack: $f"
  tar xzf "$f" -C .
fi
# done labels once
grep -o '"label": "RECON35_[^"]*"' ~/searches.log 2>/dev/null | sed 's/.*"\(RECON35_[^"]*\)"/\1/' | sort -u > ~/done35.txt || true
N=$(find recon35 -name '*.txt' | wc -l); i=0; r=0
for f in $(find recon35 -name '*.txt' | sort); do
  i=$((i+1))
  rel=${f#recon35/}
  L="RECON35_$(echo "$rel" | sed 's|/|_|g;s|\.txt$||')"
  if ! grep -qxF "$L" ~/done35.txt 2>/dev/null; then
    r=$((r+1))
    python3 hunt.py solvefile "$DIR/$f" --fast --path "m/84'/0'/0'/0/0" --gap 1 --password-file "$HOME/.huntpw" --label "$L" >/dev/null 2>&1 || true
    if [ -f ~/FOUND_SECRET.txt ]; then echo; echo "HIT in $L"; break; fi
  fi
  printf "\rRECON35 %d/%d (run %d)" $i $N $r
done
echo; echo ALLDONE
grep -c '"address_match": true' ~/searches.log 2>/dev/null || true
ls -l ~/FOUND_SECRET.txt 2>/dev/null || true
