#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -B - <<'PY'
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run, check_output
import sys
with TemporaryDirectory(dir='.') as d:
    binary=Path(d).resolve()/'prefix'
    table=Path(d)/'rows'
    run(['c++','-std=c++17','-O3','prefix.cpp','-o',binary],check=True)
    with table.open('wb') as fp:
        run([binary],check=True,stdout=fp)
    out=check_output([sys.executable,'-B','certificate.py',table])
    if out != Path("check.txt").read_bytes():
        raise SystemExit("transcript mismatch")
    print(out.decode("ascii"),end="")
PY
