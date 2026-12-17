#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
g++ -std=c++17 -O3 -Wall -Wextra verify.cpp -o "$tmp/verify"
"$tmp/verify" > "$tmp/verify.txt"
diff -u verify.txt "$tmp/verify.txt"
python3 -I check.py > "$tmp/check.txt"
diff -u check.txt "$tmp/check.txt"
cat "$tmp/verify.txt" "$tmp/check.txt"
