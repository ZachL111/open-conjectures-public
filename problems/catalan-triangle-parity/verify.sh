#!/bin/sh
# Rerun both exact checks and compare with the recorded transcripts.
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 -I verify.py > "$tmp/verification.txt"
diff -u verification.txt "$tmp/verification.txt"
python3 -I second.py > "$tmp/second.txt"
diff -u second.txt "$tmp/second.txt"
echo 'Catalan triangle checks passed'
