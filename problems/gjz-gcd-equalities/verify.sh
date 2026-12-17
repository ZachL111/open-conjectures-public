#!/usr/bin/env bash
# Runs both independent checkers and compares their output with the transcripts. Python 3.9 or later, standard library only.
set -euo pipefail
cd "$(dirname "$0")"
out=$(mktemp)
trap 'rm -f -- "$out"' EXIT
python3 -I verify.py > "$out"
diff -u expected.log "$out"
echo "verify.py: output matches expected.log"
python3 -I second.py > "$out"
diff -u second.log "$out"
echo "second.py: output matches second.log"
