#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -r "$work"' EXIT
python3 -B ../local.py > "$work/check"
python3 -B compact2.py >> "$work/check"
python3 -B saddle.py >> "$work/check"
diff -u angular.log "$work/check"
"${CXX:-clang++}" -O3 -std=c++17 -pthread finite2.cpp -o "$work/finite2"
"$work/finite2" 1 129 "${JOBS:-3}" > "$work/raw"
sed 's/m=//' "$work/raw" | sort -n | sed 's/^/m=/' > "$work/sorted"
diff -u finite2.log "$work/sorted"
