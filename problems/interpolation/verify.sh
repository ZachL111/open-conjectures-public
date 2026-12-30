#!/bin/sh
# Exact arithmetic checks for the scalar comparisons and the 97 examples.
set -eu
cd "$(dirname "$0")"
python3 -I -B scalar.py
python3 -I -B values.py | diff -u minima.txt -
echo "All 97 minima agree with the first check."
python3 -I -B audit.py
echo "The second calculation passed for all 97 examples."
