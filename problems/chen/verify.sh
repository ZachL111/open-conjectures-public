#!/bin/sh
set -eu
cd "$(dirname "$0")"
log=$(python3 -I -B check.py)
printf '%s\n' "$log" | diff -u check.txt -
printf '%s\n' "$log"
