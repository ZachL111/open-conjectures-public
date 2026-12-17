#!/usr/bin/env bash
# Repeat the two Python checks and both C++ searches and compare with the recorded transcripts.
# Default: searches up to the counterexample 4782975 (under a minute in all).
# With the argument "full" the searches run up to 10^8 (a few minutes each, about 400 MB of memory).
# The Lean proof is checked separately by lean/verify.sh.
set -euo pipefail
cd "$(dirname "$0")"
python3 -B verify.py | diff -u verify.txt -
python3 -B second.py | diff -u second.txt -
build=$(mktemp -d)
trap 'rm -rf "$build"' EXIT
for i in 1 2; do
    clang++ -O2 -std=c++17 -o "$build/search$i" "search$i.cpp"
    for N in 20000 4782975 ${1:+100000000}; do
        [[ "$N" == 100000000 && "${1:-}" != full ]] && continue
        out=$("$build/search$i" "$N")
        echo "$out"
        want=$(awk -v cmd="./search$i $N" 'index($0,"$ ")==1 {on=(index($0,"$ " cmd)==1 && (length($0)==length("$ " cmd) || substr($0,length("$ " cmd)+1,1)==" ")); next} on' "search$i.txt")
        [[ -n "$want" && "$out" == "$want" ]] || { echo "search$i $N differs from search$i.txt" >&2; exit 1; }
    done
done
echo "chung-gcd-band: transcripts reproduced"
