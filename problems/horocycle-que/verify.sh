#!/bin/sh
set -eu
cd "$(dirname "$0")"
out=$(mktemp)
trap 'rm -f "$out"' EXIT HUP INT TERM
python3 -B checks.py > "$out"
diff -u checks.txt "$out"
cat "$out"
