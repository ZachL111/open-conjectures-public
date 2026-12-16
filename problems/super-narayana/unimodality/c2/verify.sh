#!/bin/sh
# Verify every finite input used by the manuscript.
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -r "$work"' EXIT
case "$#" in
    0) extra=0 ;;
    1) test "$1" = "--extended" || exit 2
       extra=1 ;;
    *) exit 2 ;;
esac
export PYTHONOPTIMIZE=0
python3 -B -c 'if not __debug__: raise RuntimeError("Enable assertions")'
"${CXX:-clang++}" -std=c++17 -O3 -ftrapv transport.cpp -o "$work/transport"
"$work/transport" 30 > "$work/transport.log"
diff -u transport.log "$work/transport.log"
python3 -B explicit.py 16
echo 'Transfer checks passed'
./verify-angular.sh
echo 'First angular and finite checks passed'
./large/verify.sh
if test "$extra" = 1; then
    python3 -B direct.py > "$work/small"
    diff -u direct.log "$work/small"
    python3 -B direct.py --boundary > "$work/edge"
    diff -u boundary.log "$work/edge"
    python3 -B explicit.py 30 > "$work/explicit.log"
    diff -u explicit.log "$work/explicit.log"
    echo 'Additional comparisons passed'
fi
