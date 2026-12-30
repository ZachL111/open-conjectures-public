#!/bin/sh
set -eu
cd "$(dirname "$0")"
result=$(python3 verify.py)
printf '%s\n' "$result" | diff -u check.txt -
printf '%s\n' "$result"
