#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -r "$work"' EXIT
python3 -B ../../local.py
python3 -B ../../bounds.py
python3 -B variance.py > "$work/inner"
python3 -B inner.py >> "$work/inner"
diff -u inner.log "$work/inner"
for src in compact harmonic sector
do
    "${CXX:-clang++}" -O3 -std=c++17 -ftrapv "$src.cpp" -o "$work/$src"
done
"$work/compact" > "$work/short"
python3 -B compact_tail.py >> "$work/short"
diff -u compact.log "$work/short"
"$work/harmonic" > "$work/long"
"$work/sector" >> "$work/long"
python3 -B scalars.py >> "$work/long"
diff -u outer.log "$work/long"
echo 'Large-index analytical checks passed'
if test "${1:-}" = --analytic-only; then exit 0; fi
"${CXX:-clang++}" -O3 -std=c++17 -pthread finite.cpp -o "$work/finite"
"$work/finite" 1 129 "${JOBS:-3}" > "$work/raw"
sed 's/l=//' "$work/raw" | sort -n | sed 's/^/l=/' > "$work/sorted"
diff -u finite.log "$work/sorted"
echo 'Large-index finite checks passed'
