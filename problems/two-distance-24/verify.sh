#!/bin/sh
# All checks are exact. Requires Python 3.9+ and a C++17 compiler with __int128.
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d "${TMPDIR:-/tmp}/two-distance-24.XXXXXXXX")
trap 'rm -f "$work/planes" "$work/results.txt"; rmdir "$work"' EXIT
trap 'exit 1' INT TERM HUP
"${CXX:-c++}" -std=c++17 -O2 planes.cc -o "$work/planes"
{
    python3 -E -s -B levels.py
    "$work/planes"
    for script in type4/golrank type4/nonalt type4/octdet type4/type4_301 \
                  type3/reduction type3/check type3/replay
    do
        printf '%s\n' "Running $script.py"
        python3 -E -s -B "$script.py"
    done
} > "$work/results.txt"
cat "$work/results.txt"
diff -u results.txt "$work/results.txt"
