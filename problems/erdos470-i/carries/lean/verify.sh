#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export LEAN_PATH="$tmp${LEAN_PATH:+:$LEAN_PATH}"
cp ../../squares/lean/WeirdSquares.lean ../../squares/lean/PrimePowers.lean "$tmp/"
cp lean-toolchain Carries.lean Five.lean AuditCarries.lean "$tmp/"
(
    cd "$tmp"
    for src in WeirdSquares PrimePowers Carries Five
    do
        lean -j1 -DwarningAsError=true -o "$src.olean" "$src.lean"
    done
    lean -j1 -DwarningAsError=true AuditCarries.lean > axioms.txt
)
diff -u axioms.txt "$tmp/axioms.txt"
cat "$tmp/axioms.txt"
