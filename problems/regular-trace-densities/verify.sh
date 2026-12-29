#!/bin/sh
set -eu
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
python3 -c 'import sys; assert sys.version_info >= (3,10), "use Python 3.10 or later"'
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
for file in *.py; do
    python3 "$file" > "$work/result"
    diff -u "${file%.py}.txt" "$work/result"
    tail -1 "$work/result"
done
