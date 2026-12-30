#!/bin/sh
set -eu
cd "$(dirname "$0")"
out=$(mktemp)
trap 'rm -f "$out"' EXIT
python3 -E verify.py > "$out"
diff -u certificate.txt "$out"
python3 -E fold.py > "$out"
diff -u folds.txt "$out"
printf '%s\n' 'Four bounds and three finite-cycle trace computations reproduced.'
