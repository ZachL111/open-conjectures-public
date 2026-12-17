#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp ../../largest/lean/Intervals.lean Pairing.lean "$tmp/"
lean -j1 -DwarningAsError=true -R "$tmp" -o "$tmp/Intervals.olean" "$tmp/Intervals.lean"
LEAN_PATH="$tmp:${LEAN_PATH:-}" lean -j1 -DwarningAsError=true -R "$tmp" "$tmp/Pairing.lean"
