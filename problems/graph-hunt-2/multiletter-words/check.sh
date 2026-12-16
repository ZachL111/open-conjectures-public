#!/bin/bash
# Run from the manuscript folder. Generated trees are checked as a stream.
set -euo pipefail
build=$(mktemp -d .clock-check.XXXXXXXX)
cleanup() {
    for f in "$build"/generate "$build"/verify; do
        if [[ -f "$f" ]]; then unlink "$f"; fi
    done
    rmdir "$build"
}
trap cleanup EXIT
c++ -std=c++17 -O3 -ffp-contract=off generate.cpp -o "$build/generate"
c++ -std=c++17 -O3 verify.cpp -o "$build/verify"
python3 -B cases.py | "$build/generate" | "$build/verify"
