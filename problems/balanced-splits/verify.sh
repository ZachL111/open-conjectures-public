#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
g++ -O3 -std=c++17 -ftrapv pair.cpp -o "$tmp/pair"
python3 -I strip.py > "$tmp/output"
"$tmp/pair" >> "$tmp/output"
python3 -I c9.py >> "$tmp/output"
diff -u verify.txt "$tmp/output"
cat "$tmp/output"
