#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -B check_winding.py
python3 -B transfer.py
