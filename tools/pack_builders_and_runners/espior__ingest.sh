#!/bin/bash
# Espior step 1 wrapper: ./ingest.sh /path/to/book.pdf [workname]
set -e
cd "$(dirname "$0")"
B="$1"; N="${2:-$(basename "${B%.*}")}"
mkdir -p "work/$N"
nice -n 15 python3 ingest.py "$B" --out "work/$N"
