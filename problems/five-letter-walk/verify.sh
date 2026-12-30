#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -B - <<'PY'
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import PIPE, run, check_output
import sys
with TemporaryDirectory(dir='.') as d:
    program = Path(d).resolve()/'prefix'
    boxes = Path(d)/'boxes.txt'
    run(['clang++', '-std=c++17', '-O3', '-ftrapv', 'prefix.cpp', '-o', program],
        check=True)
    with open('word.txt','rb') as source, boxes.open('wb') as output:
        first = run([program], stdin=source, stdout=output, stderr=PIPE, check=True).stderr
    with boxes.open('rb') as stream:
        last = check_output([sys.executable, '-B', 'finish.py'], stdin=stream)
    plane = check_output([sys.executable, '-B', 'check_plane.py'])
    result = first+last+plane
    print(result.decode('ascii'), end='')
    if result != Path('check.txt').read_bytes():
        raise SystemExit("transcript mismatch")
PY
