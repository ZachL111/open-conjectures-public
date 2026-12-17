#!/bin/sh
set -eu
cd "$(dirname "$0")"
dir=$(mktemp -d)
trap 'rm -rf "$dir"' EXIT
for script in budget alternate constants
do
  python3 -IB "$script.py" >"$dir/$script.txt"
  diff -u "$script.txt" "$dir/$script.txt"
  echo "$script matched"
done
