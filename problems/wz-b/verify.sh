#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -r "$work"' EXIT
python3 -B small.py > "$work/small"
diff -u small.log "$work/small"
python3 -B local_b.py > "$work/analytic"
for src in compact_b harmonic_b
do
    "${CXX:-clang++}" -std=c++17 -O3 -ftrapv "$src.cpp" -o "$work/$src"
    "$work/$src" >> "$work/analytic"
done
python3 -B tails_b.py >> "$work/analytic"
diff -u analytic.log "$work/analytic"
echo 'Small residues and analytic checks passed'
python3 -B fixed.py 5 49 > "$work/fixed"
diff -u fixed.log "$work/fixed"
echo 'Horner checks passed'
"${CXX:-clang++}" -O3 -std=c++17 -pthread finite.cpp -o "$work/finite"
"$work/finite" 50 599 "${JOBS:-3}" > "$work/raw"
sed 's/m=//' "$work/raw" | sort -n | sed 's/^/m=/' > "$work/finite-log"
diff -u finite.log "$work/finite-log"
echo 'Finite sweep passed'
