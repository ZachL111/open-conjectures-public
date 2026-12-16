#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 -B ../check.py | diff -u ../check.txt -
python3 -B deficiency.py | diff -u deficiency.txt -
python3 -B layers.py | diff -u layers.txt -
echo "All three transcripts matched."
