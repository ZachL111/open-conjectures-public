#!/usr/bin/env bash
# Recheck from source against a prebuilt, read-only Mathlib dependency tree.
set -euo pipefail
cd "$(dirname "$0")"
packages=${1:-"$PWD/.lake/packages"}
expected=0df444a360eaa60ab8c11dca51a86af692955474
revision=$(git -C "$packages/mathlib" rev-parse HEAD)
if [[ "$revision" != "$expected" ]]; then
    echo "Expected Mathlib $expected, found $revision" >&2
    exit 1
fi
export LEAN_NUM_THREADS=1
LEAN_PATH=""
for lib in "$packages"/*/.lake/build/lib/lean; do
    LEAN_PATH="$LEAN_PATH:$lib"
done
export LEAN_PATH="${LEAN_PATH#:}"
lean --version
printf 'Mathlib %s\n' "$revision"
lean -j1 -DwarningAsError=true ChungGcdBand.lean
