#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
audit_harmonics() {
    file=$1
    shift
    echo "$file"
    c++ -Wno-return-type -std=c++17 -ftrapv -O3 "-DSOURCE=\"../../$file.cpp\"" harmonics.cpp -o "$tmp/test"
    "$tmp/test" "$@"
}
audit_harmonics wz-b/harmonic_b 600 16 300 16 150 16 100 16 50 16 40 16
audit_harmonics wz-dixon/harmonic 307 16 200 16 100 16 50 16 25 16
audit_harmonics wz-g2/harmonic 240 16 120 16 60 16 25 16
audit_harmonics wz-sporadic/harmonic 700 64 350 64 175 64 87 64 43 64 35 64
audit_harmonics wz-partitions/harmonic 500 48 250 48 125 48 62 16 32 16 25 16 22 16
audit_harmonics wz-f4/harmonic 500 64 250 48 125 48 62 16 32 16 25 16 22 16 18 16
audit_harmonics chen-wang/harmonic 500 64 250 64 125 48 62 16 32 16 25 16 22 16 18 16 15 16 12 16
