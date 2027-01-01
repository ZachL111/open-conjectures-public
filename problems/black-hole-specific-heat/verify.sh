#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONOPTIMIZE=0
python3 check.py
python3 collocation.py
