#!/bin/sh
# Run with Python 3.9+ and a C++17 compiler named c++.
set -eu
cd "$(dirname "$0")"
for src in ArithmeticCheck ShellCheck LayerCheck LeechVerify
do
    printf '%s\n' "Running $src.py"
    actual=$(python3 -E -s -B "$src.py")
    printf '%s\n' "$actual" | diff -u "$src.txt" -
    printf '%s\n' "$actual"
done
