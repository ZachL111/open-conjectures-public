#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp check.py "$tmp/"
"${CXX:-c++}" -O3 -std=c++17 pairs.cpp -o "$tmp/pairs"
python3 "$tmp/check.py"
python3 cluster.py
