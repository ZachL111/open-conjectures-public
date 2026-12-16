#!/bin/sh
# Rebuild all integer checks under the system temporary directory.
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
export LC_ALL=C
tmp=$(mktemp -d)
trap 'rm -r "$tmp"' EXIT
python3 profiles.py > "$tmp/profiles"
python3 inputs.py > "$tmp/finite"
python3 checks.py > "$tmp/scalars"
for name in moments compact harmonic; do
    "${CXX:-c++}" -std=c++17 -O3 -ftrapv "$name.cpp" -o "$tmp/$name"
    "$tmp/$name" < "$tmp/profiles" >> "$tmp/scalars"
done
diff -u analytic.log "$tmp/scalars"
echo 'Analytic certificates passed'
"${CXX:-c++}" -std=c++17 -O3 -pthread -ftrapv finite.cpp -o "$tmp/sweep"
"$tmp/sweep" 1400 "${JOBS:-3}" < "$tmp/finite" > "$tmp/results"
sort "$tmp/results" > "$tmp/sorted"
diff -u finite.log "$tmp/sorted"
echo 'Finite differences passed'
python3 audit.py
