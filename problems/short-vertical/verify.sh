#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
python3 test_traces.py > "$tmp"
diff -u check.txt "$tmp"
cat "$tmp"
