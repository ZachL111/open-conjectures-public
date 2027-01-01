#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
"${CXX:-c++}" -std=c++17 -O3 -Wall -Wextra -pedantic window.cpp -o "$tmp/window"
"$tmp/window"
