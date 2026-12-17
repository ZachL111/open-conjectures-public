#!/usr/bin/env bash
# Repeat both exact computations and compare with the recorded transcripts (about two minutes).
set -euo pipefail
cd "$(dirname "$0")"
python3 -B check.py | diff -u check.txt -
python3 -B second.py | diff -u second.txt -
echo "weighted voter: both transcripts reproduced"
