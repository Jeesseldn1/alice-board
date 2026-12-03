#!/data/data/com.termux/files/usr/bin/bash
set -e
cd ~ || exit 1
termux-wake-lock 2>/dev/null || true
HUNT=$(find ~ -maxdepth 3 -name hunt.py -not -path '*/.*' 2>/dev/null | head -1)
[ -n "$HUNT" ] || { echo "hunt.py not found"; exit 1; }
DIR=$(dirname "$HUNT"); cd "$DIR"
if [ ! -d recon36 ]; then
  f=$(find ~/storage/downloads ~/storage/shared/Download ~/downloads -name 'recon36*.tar.gz' 2>/dev/null | head -1)
  echo "pack: $f"; tar xzf "$f" -C .
fi
grep -o '"label": "RECON36_[^"]*"' ~/searches.log 2>/dev/null | sed 's/.*"\(RECON36_[^"]*\)"/\1/' | sort -u > ~/done36.txt || true
N=$(find recon36 -name '*.txt' | wc -l); i=0; r=0
for f in $(find recon36 -name '*.txt' | sort); do
  i=$((i+1)); rel=${f#recon36/}
  L="RECON36_$(echo "$rel" | sed 's|/|_|g;s|\.txt$||')"
  if ! grep -qxF "$L" ~/done36.txt 2>/dev/null; then
    r=$((r+1))
    python3 hunt.py solvefile "$DIR/$f" --fast --path "m/84'/0'/0'/0/0" --gap 1 --password-file "$HOME/.huntpw" --label "$L" >/dev/null 2>&1 || true
    if [ -f ~/FOUND_SECRET.txt ]; then echo; echo "HIT in $L"; break; fi
  fi
  printf "\rRECON36 %d/%d (run %d)" $i $N $r
done
echo; echo ALLDONE
grep -c '"address_match": true' ~/searches.log 2>/dev/null || true
ls -l ~/FOUND_SECRET.txt 2>/dev/null || true
