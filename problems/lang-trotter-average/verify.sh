#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONOPTIMIZE=0
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
(
    python3 check_constants.py
    python3 check_family.py
    python3 check_local.py
) > "$tmp"
diff -u check.txt "$tmp"
cat "$tmp"
