#!/bin/sh
set -eu
cd "$(dirname "$0")"
out=$(mktemp)
trap 'rm -f "$out"' EXIT
python3 -I verify.py --direct > "$out"
diff -u verify.txt "$out"
cat "$out"
