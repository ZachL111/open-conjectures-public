#!/bin/sh
set -eu
cd "$(dirname "$0")"
temp=$(mktemp)
trap 'rm -f "$temp"' EXIT
python3 -B check.py > "$temp"
diff -u check.txt "$temp"
cat "$temp"
