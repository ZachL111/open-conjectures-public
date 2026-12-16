#!/bin/bash
# Reuse the companion's generator and integer verifier, with a different word list.
set -euo pipefail
cd "$(dirname "$0")"
root=../multiletter-words
build=$(mktemp -d)
trap 'rm -rf "$build"' EXIT
c++ -std=c++17 -O3 -ffp-contract=off "$root/generate.cpp" -o "$build/generate"
c++ -std=c++17 -O3 -DSPARE_WORDS "$root/verify.cpp" -o "$build/verify"
printf '%s\n' 00112 01012 0110112 | "$build/generate" | "$build/verify"
