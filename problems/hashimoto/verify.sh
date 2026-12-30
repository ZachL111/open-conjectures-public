#!/bin/sh
set -eu
cd "$(dirname "$0")"
actual=$(python3 -B check.py)
printf '%s\n' "$actual" | diff -u check.txt -
printf '%s\n' "$actual"
