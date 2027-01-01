#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
python3 verify.py
python3 verify_kurtosis.py
python3 witness.py
python3 affinity.py
