#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
export LC_ALL=C
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 inputs.py > "$tmp/inputs"
python3 audit.py
python3 checks.py > "$tmp/scalars"
python3 low.py >> "$tmp/scalars"
for name in moments compact harmonic; do
    "${CXX:-c++}" -std=c++17 -O3 -ftrapv "$name.cpp" -o "$tmp/$name"
    "$tmp/$name" < "$tmp/inputs" >> "$tmp/scalars"
done
diff -u analytic.log "$tmp/scalars"
echo 'Analytic certificates passed'
"${CXX:-c++}" -std=c++17 -O3 -pthread finite.cpp -o "$tmp/sweep"
"$tmp/sweep" "${JOBS:-3}" < "$tmp/inputs" > "$tmp/results"
sort "$tmp/results" > "$tmp/sorted"
diff -u finite.log "$tmp/sorted"
echo 'Finite differences passed'
