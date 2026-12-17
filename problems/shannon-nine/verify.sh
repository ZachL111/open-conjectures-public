#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
g++ -std=c++17 -O3 -march=native verify.cpp -o "$tmp/verify"
OMP_NUM_THREADS=6 "$tmp/verify" > "$tmp/output"
diff -u verify.txt "$tmp/output"
cat "$tmp/output"
