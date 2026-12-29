#!/bin/sh
# Keep the published transcript and point counts read-only.
set -eu
cd "$(dirname "$0")"
temp=$(mktemp -d)
trap 'rm -rf "$temp"' EXIT
"${CXX:-c++}" -std=c++17 -O3 points.cpp -o "$temp/points"
"$temp/points" > "$temp/counts.txt"
diff -u counts.txt "$temp/counts.txt"
echo "All ten independent point counts match."
python3 verify.py > "$temp/verify.txt"
diff -u verify.txt "$temp/verify.txt"
cat "$temp/verify.txt"
