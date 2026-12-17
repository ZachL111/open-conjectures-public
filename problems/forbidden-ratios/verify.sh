#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
g++ -std=c++17 -O3 -fopenmp verify.cpp -o "$tmp/verify"
OMP_NUM_THREADS=${OMP_NUM_THREADS:-4} "$tmp/verify" > "$tmp/vr.txt"
diff -u verify.txt "$tmp/vr.txt"
g++ -std=c++17 -O3 powers.cpp -o "$tmp/powers"
"$tmp/powers" > "$tmp/pw.txt"
diff -u powers.txt "$tmp/pw.txt"
python3 -I example.py > "$tmp/ex.txt"
diff -u example.txt "$tmp/ex.txt"
cat "$tmp/vr.txt" "$tmp/pw.txt" "$tmp/ex.txt"
