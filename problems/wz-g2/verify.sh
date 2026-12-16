#!/bin/sh
# Use the same build in a temporary directory for both branches of the proof.
set -eu
cd "$(dirname "$0")"
export LC_ALL=C PYTHONDONTWRITEBYTECODE=1
work=$(mktemp -d)
trap 'rm -r "$work"' EXIT
python3 checks.py > "$work/analytic"
for name in variance compact harmonic; do
    "${CXX:-c++}" -std=c++17 -O3 -ftrapv "$name.cpp" -o "$work/$name"
    "$work/$name" >> "$work/analytic"
done
diff -u analytic.log "$work/analytic"
echo 'Analytic inequalities passed'
"${CXX:-c++}" -std=c++17 -O3 -pthread -ftrapv finite.cpp -o "$work/products"
"$work/products" 239 "${JOBS:-3}" > "$work/results"
sort "$work/results" > "$work/sorted"
diff -u finite.log "$work/sorted"
echo 'All first differences and ties passed'
python3 small.py > "$work/direct"
python3 constant_term.py >> "$work/direct"
diff -u direct.log "$work/direct"
echo 'Independent product and Laurent comparisons passed'
