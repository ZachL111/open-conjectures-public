#!/usr/bin/env sh
set -eu
cd "$(dirname "$0")"
python3 -I -O -B check.py | diff -u check.txt -
printf '%s\n' 'Recorded finite diagnostics reproduced.'
