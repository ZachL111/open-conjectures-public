#!/bin/sh
# Reruns both exact checks and compares them with the recorded transcripts.
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 -I verify.py > "$tmp/verify.txt"
diff -u verify.txt "$tmp/verify.txt"
python3 -I second.py > "$tmp/second.txt"
diff -u second.txt "$tmp/second.txt"
echo 'Guo-Wang ballot checks reproduced (verify.py and second.py)'
