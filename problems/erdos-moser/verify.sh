#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
g++ -std=c++17 -O3 -march=native -fopenmp verify.cpp -o "$tmp/verify"
OMP_NUM_THREADS=6 "$tmp/verify" > "$tmp/output"
diff -u verify.txt "$tmp/output"
cat "$tmp/output"
python3 -I check_digits.py > "$tmp/digits"
diff -u digits.txt "$tmp/digits"
cat "$tmp/digits"
