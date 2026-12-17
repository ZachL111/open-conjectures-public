#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export OMP_NUM_THREADS=${OMP_NUM_THREADS:-4}
build() {
    "${CXX:-g++}" -std=c++17 -O3 -mavx512f -ffp-contract=off -fopenmp "$@" -lgmpxx -lgmp
}
build controls.cpp -o "$work/controls"
build -DMIDDLE controls.cpp -o "$work/controls2"
"$work/controls"
"$work/controls2"
build far.cpp -o "$work/far"
build middle.cpp -o "$work/middle"
"$work/far" 0 11 > "$work/far.txt"
diff -u far.txt "$work/far.txt"
"$work/middle" > "$work/middle.txt"
diff -u middle.txt "$work/middle.txt"
echo 'Both direct comparisons passed.'
sh verify_near.sh
