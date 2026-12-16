#!/usr/bin/env bash
# Rebuild and compare every certificate for the full conjecture from source.
set -euo pipefail
cd "$(dirname "$0")"
stage=$(mktemp -d)
trap 'rm -rf -- "$stage"' EXIT
for checker in core local compact far bounds strict; do
    python3 -B "$checker.py"
done | tee "$stage/analytic.log"
diff -u analytic.log "$stage/analytic.log"
"${CXX:-c++}" -std=c++17 -O3 -pthread finite.cpp -o "$stage/finite"
"$stage/finite" 1 199 "${JOBS:-2}" | LC_ALL=C sort -t= -k2,2n > "$stage/finite.log"
diff -u finite.log "$stage/finite.log"
echo 'Analytic, strictness and finite checks reproduced'
