#!/usr/bin/env bash
# Box runner for an F6 pack. BUILD only until user says go.
# Usage: run_box.sh <variant> [--gate-only] [--max-shards N] ...
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
VARIANT="${1:?variant}"; shift || true
cd "$ROOT"
export PYTHONUNBUFFERED=1
EXPECTED=0
case "$VARIANT" in
  f6_core_slip) EXPECTED=1721990 ;;
  f4_inside) EXPECTED=1834 ;;
  f6_plus_evidence) EXPECTED=9225285 ;;
  f6_plusplus) EXPECTED=33513561 ;;
  f6_hail_mary) EXPECTED=106533028 ;;
esac
exec python3 f6_packs/common/stream_run.py "$VARIANT" \
  --pack-dir "f6_packs/$VARIANT" \
  --expected-lists "$EXPECTED" \
  --shard-lists 400 \
  "$@"
