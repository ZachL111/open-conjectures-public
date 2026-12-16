#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 constants.py
python3 local_integral.py > "$tmp/local"
diff -u local.log "$tmp/local"
./run-profile.sh > "$tmp/profile"
diff -u profile.log "$tmp/profile"
./run-harmonics.sh > "$tmp/harmonics"
diff -u harmonics.log "$tmp/harmonics"
echo 'Local integrals, profile tables and harmonic tables passed'
