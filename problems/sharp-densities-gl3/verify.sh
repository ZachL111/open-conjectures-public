#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp="$(mktemp)"
trap 'rm -f "$tmp"' EXIT
python3 verify.py > "$tmp"
diff -u verify.txt "$tmp"
cat "$tmp"
