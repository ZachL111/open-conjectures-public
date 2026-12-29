#!/bin/sh
set -eu
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
result=$(mktemp)
trap 'rm -f "$result"' EXIT
python3 check.py > "$result"
diff -u check.txt "$result"
cat "$result"
