#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 verify.py > "$tmp/main"
diff -u verify.txt "$tmp/main"
python3 crosscheck.py > "$tmp/other"
tail -n 8 "$tmp/main" | head -n 7 > "$tmp/rows"
diff -u "$tmp/rows" "$tmp/other"
cat "$tmp/main"
echo "The independent enumeration reproduces all seven rows."
