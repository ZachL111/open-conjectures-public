#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export PYTHONOPTIMIZE=0
for name in check transfer denominators
do
    python3 -B "$name.py" > "$tmp/$name"
    diff -u "$name.log" "$tmp/$name"
done
echo 'Guo-Wang direct, transfer and denominator checks passed'
