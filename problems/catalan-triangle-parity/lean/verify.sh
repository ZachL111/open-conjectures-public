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
out=$(mktemp -d "$PWD/.check-XXXXXXXX")
trap 'rm -rf -- "$out"' EXIT
mkdir -p "$out/CatParity"
export LEAN_PATH="$out"
for lib in "$packages"/*/.lake/build/lib/lean; do
    export LEAN_PATH="$LEAN_PATH:$lib"
done
lean --version
printf 'Mathlib %s\n' "$revision"
if grep -nE '\b(sorry|admit|native_decide|axiom)\b' CatParity.lean CatParity/*.lean; then
    echo "Forbidden token found" >&2
    exit 1
fi
for module in CatParity/Base CatParity/Chain CatParity/Bits CatParity/Count CatParity/Catalan CatParity/Square CatParity; do
    printf 'Checking %s.lean\n' "$module"
    lean -j1 -DwarningAsError=true -o "$out/$module.olean" "$module.lean"
done
