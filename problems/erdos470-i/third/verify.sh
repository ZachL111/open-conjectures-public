#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export OMP_NUM_THREADS=${OMP_NUM_THREADS:-6}
build() {
    "${CXX:-g++}" -std=c++17 -O3 -mavx512f -ffp-contract=off -fopenmp "$@" -lgmpxx -lgmp
}
python3 -IB fourth.py > "$work/fourth.txt"
diff -u fourth.txt "$work/fourth.txt"
build planted.cpp -o "$work/plain"
build -DWHEEL23 planted.cpp -o "$work/wheel"
for mode in plain wheel
do
    "$work/$mode" > "$work/$mode.txt"
    diff -u planted.txt "$work/$mode.txt"
done
build -DSEVEN third.cpp -o "$work/seven"
{
    "$work/seven" 7
    "$work/seven" 11
} > "$work/seven.txt"
diff -u seven.txt "$work/seven.txt"
echo 'Control, fourth-prime and seven-base checks complete.'
build third.cpp -o "$work/default"
build -DPRIME23 third.cpp -o "$work/prime23"
build -DWHEEL23 third.cpp -o "$work/wheel23"
compare() {
    "$work/$1" "$2" > "$work/$3"
    diff -u "$3" "$work/$3"
    echo "$3 matched."
}
compare default 7 eight7.txt
compare default 11 eight11.txt
compare prime23 7 three23seven.txt
compare wheel23 11 three23eleven.txt
build -DSQUARE3 -DSEVEN third.cpp -o "$work/sqseven"
build -DSQUARE3 third.cpp -o "$work/sqeight"
for prog in sqseven sqeight
do
    {
        "$work/$prog" 7
        "$work/$prog" 11
    } > "$work/$prog.txt"
    diff -u "$prog.txt" "$work/$prog.txt"
    echo "$prog.txt matched."
done
build -DFINAL3 third.cpp -o "$work/final3"
compare final3 11 final3.txt
for prog in near11_controls near11
do
    "${CXX:-g++}" -std=c++17 -O3 -ffp-contract=off "$prog.cpp" -lgmpxx -lgmp -o "$work/$prog"
    "$work/$prog" > "$work/$prog.txt"
    diff -u "$prog.txt" "$work/$prog.txt"
    echo "$prog.txt matched."
done
