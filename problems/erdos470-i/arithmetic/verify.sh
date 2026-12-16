#!/bin/sh
set -eu
cd "$(dirname "$0")"
output=$(mktemp)
trap 'rm -f "$output"' EXIT
for name in six audit
do
    python3 -IB "$name.py" > "$output"
    diff -u "$name.txt" "$output"
    echo "$name passed"
done
