#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export LEAN_PATH="$tmp${LEAN_PATH:+:$LEAN_PATH}"
for src in WeirdSquares PrimePowers
do
    lean -j1 -DwarningAsError=true -o "$tmp/$src.olean" "$src.lean"
done
lean -j1 -DwarningAsError=true AuditSquares.lean > "$tmp/axioms.txt"
diff -u axioms.txt "$tmp/axioms.txt"
cat "$tmp/axioms.txt"
