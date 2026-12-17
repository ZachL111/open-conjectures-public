#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cxx=${CXX:-g++}
for program in near near_controls
do
    "$cxx" -std=c++17 -O3 -ffp-contract=off "$program.cpp" -lgmpxx -lgmp -o "$work/$program"
done
"$work/near_controls" > "$work/near_controls.txt"
diff -u near_controls.txt "$work/near_controls.txt"
pids=
for i in 0 1 2 3 4
do
    "$work/near" "$i" 5 20000000000 > "$work/out$i" &
    pids="$pids $!"
done
failed=0
for pid in $pids
do
    wait "$pid" || failed=1
done
test "$failed" = 0
cat "$work"/out[0-4] > "$work/near.txt"
diff -u near.txt "$work/near.txt"
echo 'Both near comparisons passed.'
