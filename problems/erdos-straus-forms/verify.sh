#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 -I verify.py > "$tmp/output"
diff -u verify.txt "$tmp/output"
python3 -I bilinear.py > "$tmp/second"
diff -u bilinear.txt "$tmp/second"
cat "$tmp/output" "$tmp/second"
