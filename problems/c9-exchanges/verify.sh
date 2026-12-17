#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
g++ -std=c++17 -O3 cube.cpp -o "$tmp/cube"
python3 -I covers.py > "$tmp/output"
"$tmp/cube" >> "$tmp/output"
cat lean/checked.txt >> "$tmp/output"
diff -u verify.txt "$tmp/output"
head -n 6 "$tmp/output"
