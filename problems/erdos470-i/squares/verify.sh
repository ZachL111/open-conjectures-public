#!/bin/sh
set -eu
cd "$(dirname "$0")"
result=$(python3 -IB verify.py)
printf '%s\n' "$result" | diff -u verify.txt -
printf 'All checks passed.\n'
