#!/bin/sh
set -eu
cd "$(dirname "$0")"
out=$(mktemp)
trap 'rm -f "$out"' EXIT
python3 -IB check.py > "$out"
python3 -IB content.py >> "$out"
diff -u check.txt "$out"
cat "$out"
