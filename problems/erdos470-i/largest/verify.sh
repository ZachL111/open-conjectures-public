#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
"${CXX:-g++}" -std=c++17 -O3 -fsanitize=undefined -fno-sanitize-recover=all verify.cpp -lgmpxx -lgmp -o "$tmp/test"
for cutoff in 97 61 29
do
    case "$cutoff" in
        97) extra=0 ;;
        61) extra=1 ;;
        29) extra=2 ;;
    esac
    for mode in 0 1
    do
        "$tmp/test" "$cutoff" "$extra" "$mode"
    done
done > "$tmp/output"
for part in 1 2 3 4
do
    for mode in 0 1
    do
        "$tmp/test" 31 2 "$mode" "$part"
    done
done >> "$tmp/output"
python3 -IB ratio.py >> "$tmp/output"
diff -u verify.txt "$tmp/output"
echo "Both passes matched."
