#!/bin/sh
set -eu
cd "$(dirname "$0")"
exec python3 -I check.py "${1:-4}"
