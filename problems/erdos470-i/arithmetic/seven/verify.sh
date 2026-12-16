#!/bin/sh
set -eu
cd "$(dirname "$0")"
run_test() {
    name=$1
    shift
    log=$(python3 -IB "$name.py" "$@")
    printf '%s\n' "$log" | diff -u "$name.txt" -
    printf '%s passed\n' "$name"
}
run_test low6
run_test certify
run_test prune
run_test targets 26 14
run_test cop3
run_test check3
