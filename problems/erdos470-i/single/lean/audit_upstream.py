"""Compare CyclicPrelude.lean with a local copy of openai/math.

Pass the path to lean/OAI/NumberTheory/Beal in the upstream repository at
revision d8a83e95f2784780115951f4e26343f0de305676. Read-only.
"""
from pathlib import Path
from hashlib import sha256
import sys

if len(sys.argv) != 2:
    raise SystemExit("Pass a local path to lean/OAI/NumberTheory/Beal")
folder = Path(__file__).resolve().parent
root = Path(sys.argv[1])
imports, parts = [], []
hashes = (folder / 'upstream.sha256').read_text().splitlines()
for entry in hashes:
    name, checksum = entry.split()
    raw = (root/(name+'.lean')).read_bytes()
    if sha256(raw).hexdigest() != checksum:
        raise SystemExit("Upstream file mismatch at "+name)
    text = raw.decode()
    if name == 'Cyclic/PrimeSum':
        text = text.replace('ite_eq_right', 'if_neg')
    lines = text.splitlines()
    for line in lines:
        if line.startswith('public import Mathlib.') and line not in imports:
            imports.append(line)
    start = lines.index('set_option autoImplicit false')+1
    parts.extend(['','/- '+name+'.lean -/']+lines[start:])
header = ['/- Combined from openai/math, d8a83e95f2784780115951f4e26343f0de305676.',
          'Apache-2.0. Module headers and import statements have been consolidated.',
          'The proof in Cyclic/PrimeSum uses if_neg in place of ite_eq_right for 4.33.1.',
          'This file supplies definitions and local lemmas only. -/',
          'module', ''] + imports + ['','@[expose] public section',
          'noncomputable section','set_option autoImplicit false']
if (folder / 'CyclicPrelude.lean').read_text() != '\n'.join(header+parts)+'\n':
    raise SystemExit("Local prelude differs from the specified transformation")
print(len(hashes), "upstream modules and local prelude matched")
