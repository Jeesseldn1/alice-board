#!/usr/bin/env bash
# nogate v2 build + self-test for Termux (Android).
# Builds ~/nogate_v2/nogate_c_v2 and ~/nogate_v2/nogate_batch_v2 from the seed-reuse sources in
# Jeesseldn1/alice-board (tools/nogate_c/). Does not touch any existing ~/nogate* file or ~/hunt.py.
# Runs ONLY the public BIP84 test-vector self-test. Never runs a hunt, never touches templates.
set -Eeuo pipefail
STEP="start"
trap 'echo; echo "FAILED at step: $STEP (nothing else was run)" >&2' ERR

RAW="https://raw.githubusercontent.com/Jeesseldn1/alice-board/main/tools/nogate_c"
DIR="$HOME/nogate_v2"
TEST_MN="abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon about"
EXP0="c0cebcd6c3d3ca8c75dc5ec62ebe55330ef910e2"   # hash160 of bc1qcr8te4kr609gcawutmrza0j4xv80jy8z306fyu (m/84'/0'/0'/0/0)
EXP1="9c90f934ea51fa0f6504177043e0908da6929983"   # hash160 of bc1qnjg0jd8228aq7egyzacy8cys3knf9xvrerkf9g (m/84'/0'/0'/0/1)
EXTRA_CFLAGS=""; EXTRA_LDFLAGS=""

STEP="1/6 install packages (clang openssl git libsecp256k1)"
echo "== $STEP"
if command -v pkg >/dev/null 2>&1; then
  pkg install -y clang openssl git curl
  pkg install -y libsecp256k1 || echo "pkg libsecp256k1 not installable, will try a source build"
fi
CC="$(command -v clang || command -v gcc)"
echo "compiler: $CC"

have_secp() {
  printf '#include <secp256k1.h>\nint main(void){secp256k1_context *c=secp256k1_context_create(SECP256K1_CONTEXT_NONE);return c?0:1;}\n' \
    | "$CC" -x c - -o "$HOME/.secp_probe.$$" $EXTRA_CFLAGS $EXTRA_LDFLAGS -lsecp256k1 >/dev/null 2>&1
  local rc=$?; rm -f "$HOME/.secp_probe.$$"; return $rc
}

STEP="2/6 libsecp256k1 headers + library"
echo "== $STEP"
if have_secp; then
  echo "libsecp256k1: OK (system package)"
else
  echo "libsecp256k1 not usable from pkg; building v0.7.1 from source into $DIR/secp_local"
  command -v pkg >/dev/null 2>&1 && pkg install -y autoconf automake libtool make m4 binutils
  mkdir -p "$DIR"
  rm -rf "$DIR/secp_src"
  git clone --depth 1 --branch v0.7.1 https://github.com/bitcoin-core/secp256k1 "$DIR/secp_src"
  ( cd "$DIR/secp_src" && ./autogen.sh && ./configure --prefix="$DIR/secp_local" --disable-tests --disable-exhaustive-tests --disable-benchmark && make -j2 && make install )
  EXTRA_CFLAGS="-I$DIR/secp_local/include"
  EXTRA_LDFLAGS="-L$DIR/secp_local/lib -Wl,-rpath,$DIR/secp_local/lib"
  have_secp || { echo "libsecp256k1 still unusable after source build"; false; }
  echo "libsecp256k1: OK (built from source)"
fi

STEP="3/6 download patched sources into $DIR (new folder, existing ~/nogate* untouched)"
echo "== $STEP"
mkdir -p "$DIR"
cd "$DIR"
curl -fsSL "$RAW/nogate_c.c"     -o nogate_c.c
curl -fsSL "$RAW/nogate_batch.c" -o nogate_batch.c
grep -q "derive_child_h160" nogate_c.c     || { echo "nogate_c.c is not the v2 source"; false; }
grep -q "derive_child_h160" nogate_batch.c || { echo "nogate_batch.c is not the v2 source"; false; }
echo "sha256 prefixes (expect f4d4ac3a / 824ee393):"
sha256sum nogate_c.c nogate_batch.c | cut -c1-8

build() {  # build SRC OUT : try -march=native + -lpthread, then relax
  local src="$1" out="$2"
  "$CC" -O3 -march=native $EXTRA_CFLAGS -o "$out" "$src" $EXTRA_LDFLAGS -lcrypto -lsecp256k1 -lpthread 2>/dev/null \
  || "$CC" -O3 -march=native $EXTRA_CFLAGS -o "$out" "$src" $EXTRA_LDFLAGS -lcrypto -lsecp256k1 2>/dev/null \
  || "$CC" -O3 $EXTRA_CFLAGS -o "$out" "$src" $EXTRA_LDFLAGS -lcrypto -lsecp256k1 -lpthread 2>/dev/null \
  || "$CC" -O3 $EXTRA_CFLAGS -o "$out" "$src" $EXTRA_LDFLAGS -lcrypto -lsecp256k1
}

STEP="4/6 build nogate_c_v2"
echo "== $STEP"
build nogate_c.c nogate_c_v2
STEP="5/6 build nogate_batch_v2"
echo "== $STEP"
build nogate_batch.c nogate_batch_v2
ls -l nogate_c_v2 nogate_batch_v2

STEP="6/6 self-test (public BIP84 test vector only)"
echo "== $STEP"
OUT="$(./nogate_c_v2 --one "$TEST_MN" 2)"
G0="$(printf '%s\n' "$OUT" | sed -n 1p)"
G1="$(printf '%s\n' "$OUT" | sed -n 2p)"
echo "index 0: got $G0"
echo "         exp $EXP0"
echo "index 1: got $G1"
echo "         exp $EXP1"
if [ "$G0" = "$EXP0" ] && [ "$G1" = "$EXP1" ]; then
  echo
  echo "=============== SELF-TEST PASS ==============="
  echo "Binaries: $DIR/nogate_c_v2  $DIR/nogate_batch_v2"
else
  echo
  echo "=============== SELF-TEST FAIL ===============" >&2
  STEP="6/6 self-test (hash160 mismatch, do NOT use these binaries)"
  false
fi
