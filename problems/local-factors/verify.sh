#!/bin/sh
set -eu
out=$(mktemp)
trap 'rm -f "$out"' EXIT
python3 verify.py > "$out"
diff -u verify.txt "$out"
