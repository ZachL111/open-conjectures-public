#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
python3 five.py
python3 seven.py
python3 nine.py
python3 eleven.py
python3 orbit.py
python3 degrees.py
