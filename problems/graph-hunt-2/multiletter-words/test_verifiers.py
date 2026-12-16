"""Check rejection of invalid certificate streams with the two integer verifiers."""
from pathlib import Path
import subprocess
import sys
import tempfile

here = Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError("Enable assertions")


def check(directory, flags, args, limit, tmp):
    root = here.parent / directory
    cmd = ['c++', '-std=c++17', '-O3', '-ffp-contract=off'] + flags
    gen, verify = (tmp / x for x in ('generate', 'verify'))
    for source, binary in (('generate.cpp', gen), ('verify.cpp', verify)):
        subprocess.run([*cmd, str(root / source), '-o', str(binary)], check=True)
    words = subprocess.check_output([sys.executable, '-B', str(root / 'cases.py'), *args])
    data = subprocess.check_output([str(gen)], input=words)
    assert data and data[-1:] == b'.'
    good = subprocess.check_output([str(verify)], input=data)
    assert b'Verified ' in good
    bad = [b'', b'.', bytes([65 + limit]), b'!' + data, data[:-1], data + b'.']
    for stream in bad:
        p = subprocess.run([str(verify)], input=stream, capture_output=True)
        assert p.returncode == 1 and b'Certificate rejected' in p.stderr
    print(directory, 'accepted full tree and rejected', len(bad), 'invalid streams')


if __name__ == '__main__':
    with tempfile.TemporaryDirectory() as t:
        # Three states and four states share a binary-word verifier.
        check('small-state-words', ['-DSTATES=3'], ['3'], 21, Path(t))
        check('multiletter-words', [], [], 60, Path(t))
