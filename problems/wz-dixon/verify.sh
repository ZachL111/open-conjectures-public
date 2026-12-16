#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
export LC_ALL=C
tmp=$(mktemp -d)
trap 'rm -r "$tmp"' EXIT
python3 audit.py
python3 checks.py > "$tmp/scalars"
for name in compact harmonic; do
    "${CXX:-c++}" -std=c++17 -O3 -ftrapv "$name.cpp" -o "$tmp/$name"
    "$tmp/$name" >> "$tmp/scalars"
done
diff -u analytic.log "$tmp/scalars"
echo 'Analytic certificates passed'
"${CXX:-c++}" -std=c++17 -O3 -ftrapv -pthread finite.cpp -o "$tmp/sweep"
"$tmp/sweep" 1 199 "${JOBS:-3}" > "$tmp/results"
sort "$tmp/results" > "$tmp/sorted"
diff -u strict.log "$tmp/sorted"
echo 'Strict finite differences passed'
