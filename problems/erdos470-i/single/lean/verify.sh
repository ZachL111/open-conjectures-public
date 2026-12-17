#!/bin/sh
set -eu
cd "$(dirname "$0")"
dir=$(mktemp -d)
trap 'rm -rf "$dir"' EXIT
export LEAN_PATH="$dir:$LEAN_PATH"
for src in CyclicPrelude CyclicNumerics CyclicLocal WeightedHeight
do
  lean -j1 -DwarningAsError=true -o "$dir/$src.olean" "$src.lean"
done
