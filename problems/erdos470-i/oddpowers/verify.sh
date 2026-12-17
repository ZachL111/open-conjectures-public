#!/bin/sh
set -eu
cd "$(dirname "$0")"
dir=$(mktemp -d)
trap 'rm -rf "$dir"' EXIT
python3 -IB check.py >"$dir/check.txt"
diff -u check.txt "$dir/check.txt"
echo "All finite checks matched."
