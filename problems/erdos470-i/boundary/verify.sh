#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
for p in boundary controls
do
    "${CXX:-g++}" -O3 -std=c++17 "$p.cpp" -lgmpxx -lgmp -o "$work/$p"
done
{
    "$work/controls"
    "$work/boundary" 2 50000
    "$work/boundary" 2 180000
} > "$work/actual"
cat "$work/actual"
diff -u verify.txt "$work/actual"
