#!/usr/bin/env bash
# Runs both independent checkers. Python 3.9 or later, standard library only.
set -euo pipefail
cd "$(dirname "$0")"
out=$(mktemp)
trap 'rm -f -- "$out"' EXIT
python3 -I verify.py > "$out"
diff -u expected.log "$out"
echo "verify.py: output matches expected.log"
python3 -I second.py
