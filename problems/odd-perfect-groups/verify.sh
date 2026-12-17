#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
g++ -std=c++17 -O3 sieve.cpp -o "$tmp/sieve"
"$tmp/sieve" > "$tmp/fresh"
diff -u weights.txt "$tmp/fresh"
g++ -std=c++17 -O3 crosscheck.cpp -o "$tmp/cross"
"$tmp/cross" > "$tmp/second"
diff -u weights.txt "$tmp/second"
python3 -I verify.py "$tmp/fresh" > "$tmp/output"
diff -u verify.txt "$tmp/output"
cat "$tmp/output"
