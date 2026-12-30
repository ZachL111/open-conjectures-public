#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 - <<'PY'
from pathlib import Path
from hashlib import sha256
import subprocess, sys
for row in Path("SHA256SUMS").read_text().splitlines():
    expected, name = row.split("  ", 1)
    if sha256(Path(name).read_bytes()).hexdigest() != expected:
        raise SystemExit("File changed: " + name)
out = subprocess.check_output([sys.executable, "check.py"], text=True)
if out != Path("check.txt").read_text():
    raise SystemExit("Output mismatch")
print(out, end="")
print("Checksums and recorded transcript verified.")
PY
if [ "$#" -gt 0 ]; then python3 check_source.py "$1"; fi
