#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cxx=${CXX:-g++}
"$cxx" -std=c++17 -O3 reduce.cpp -lgmpxx -lgmp -o "$work/reduce"
"$cxx" -std=c++17 -O3 -DTRACE reduce.cpp -lgmpxx -lgmp -o "$work/trace"
"$cxx" -std=c++17 -O3 -mavx512f -ffp-contract=off five.cpp -lgmpxx -lgmp -o "$work/five"
"$cxx" -std=c++17 -O3 -mavx512f -ffp-contract=off controls.cpp -lgmpxx -lgmp -o "$work/controls"

"$work/controls" > "$work/controls.txt"
diff -u controls.txt "$work/controls.txt"
python3 -IB height.py > "$work/height.txt"
diff -u height.txt "$work/height.txt"
for e in 7 11 15
do
    "$work/trace" "$e"
done > "$work/trace.txt"
diff -u trace.txt "$work/trace.txt"

{
    for e in 7 11 15
    do
        "$work/reduce" "$e"
    done
    for e in 7 11 15
    do
        "$work/five" "$e"
    done
    "$work/five" 15 13
    "$work/five" 5
} > "$work/verify.txt"
diff -u verify.txt "$work/verify.txt"
echo 'All four comparisons passed.'
