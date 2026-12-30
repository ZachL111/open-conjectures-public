#!/bin/sh
set -eu
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
for test in check_gaps.py check_slots.py check_translations.py check_linear.py
do
  printf '\nRunning %s\n' "$test"
  python3 -B "$test"
done
