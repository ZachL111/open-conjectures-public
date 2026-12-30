#!/bin/sh
set -eu
cd "$(dirname "$0")"
out=$(
    python3 -B check.py &&
    python3 -B enclosures.py &&
    python3 -B four.py
)
printf '%s\n' "$out" | diff -u check.txt -
printf '%s\n' "$out"
