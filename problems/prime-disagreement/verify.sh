#!/bin/sh
set -eu
if [ "$#" -gt 1 ]; then
    echo "Usage: sh verify.sh [path/to/Challenge.lean]" >&2
    exit 2
fi
here=$(CDPATH='' cd "$(dirname "$0")" && pwd)
out=$(mktemp)
trap 'rm -f "$out"' EXIT
trap 'exit 1' HUP INT TERM
python3 -B "$here/check.py" > "$out"
diff -u "$here/check.txt" "$out"
cat "$out"
echo "The run agrees with check.txt."
if [ "$#" -eq 1 ]; then
    python3 -B "$here/check_source.py" "$1"
fi
