#!/bin/sh
set -eu
cd "$(dirname "$0")"
temp=$(mktemp -d)
trap 'rm -r "$temp"' EXIT
for name in offsets audit; do
    python3 -I "$name.py" >"$temp/$name.txt"
    diff -u "$name.txt" "$temp/$name.txt"
    echo "$name passed"
done
