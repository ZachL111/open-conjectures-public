#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONOPTIMIZE=0
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
(
    python3 check_moments.py
) > "$tmp"
diff -u check.txt "$tmp"
cat "$tmp"
