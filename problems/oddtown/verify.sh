#!/bin/sh
set -eu
cd "$(dirname "$0")"
log=$(
  set -e
  python3 -I -B basis.py
  python3 -I -B nine.py
  python3 -I -B verify.py
  python3 -I -B verify_profiles.py
)
printf '%s\n' "$log" | diff -u checks.txt -
printf '%s\n' "$log"
