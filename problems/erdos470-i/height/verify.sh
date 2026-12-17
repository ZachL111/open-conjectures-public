#!/bin/sh
set -eu
src=$(pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cp roots.txt cert.txt moduli.txt "$work"
CXX=${CXX:-g++}
for name in pairs controls batch batch_controls; do
    "$CXX" -O3 -std=c++17 -mavx512f -ffp-contract=off -o "$work/$name" "$name.cpp" -lgmpxx -lgmp
done
cd "$work"
{
    ./controls
    ./batch_controls
    python3 "$src/checks.py"
    ./pairs -1 0
    for e in 7 11; do
        if [ "$e" = 7 ]; then digits=90; else digits=80; fi
        ./pairs "$e" 0
        ./pairs "$e" "$digits"
        ./batch "$e" "$digits"
        python3 "$src/audit.py" "$e" "$digits"
        ./pairs "$e" "$digits" "rest$e"
    done
} >actual.txt
cat actual.txt
diff -u "$src/verify.txt" actual.txt
