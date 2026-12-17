#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
"${CXX:-g++}" -std=c++17 -O3 -fsanitize=undefined -fno-sanitize-recover=all verify.cpp -lgmpxx -lgmp -o "$tmp/test"
for cutoff in 83 59 29
do
    case "$cutoff" in
        83) extra=0 ;;
        59) extra=1 ;;
        29) extra=2 ;;
    esac
    for mode in 0 1
    do
        "$tmp/test" "$cutoff" "$extra" "$mode"
    done
done > "$tmp/output"
diff -u verify.txt "$tmp/output"
echo "Both passes matched."
