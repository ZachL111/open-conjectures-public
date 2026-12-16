#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
for f in super-narayana/unimodality/c2/large wz-sporadic wz-partitions wz-f4 chen-wang; do
    cap=64
    case "$f" in super-*)cap=16;;esac
    echo "$f"
    c++ -std=c++17 -ftrapv -O3 "-DSOURCE=\"../../$f/compact.cpp\"" "-DCAP=$cap" profile.cpp -o "$tmp/test"
    "$tmp/test"
done
