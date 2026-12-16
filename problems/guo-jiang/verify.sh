#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
for name in direct expansion poles trees
do
    python3 -B "$name.py" > "$tmp/$name"
    diff -u "$name.log" "$tmp/$name"
done
echo 'Guo-Jiang direct, expansion and pole checks passed'
