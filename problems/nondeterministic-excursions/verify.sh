#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmpdir=$(mktemp -d)
trap 'rm -rf "$tmpdir"' EXIT
for name in verify second
do
    python3 -I "$name.py" > "$tmpdir/$name.txt"
    diff -u "$name.txt" "$tmpdir/$name.txt"
    cat "$tmpdir/$name.txt"
done
