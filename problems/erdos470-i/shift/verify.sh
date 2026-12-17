#!/bin/sh
set -eu
cd "$(dirname "$0")"
f=$(mktemp)
trap 'rm -f "$f"' EXIT
python3 check.py > "$f"
diff -u check.txt "$f"
cat "$f"
python3 -IB audit.py knots.txt
