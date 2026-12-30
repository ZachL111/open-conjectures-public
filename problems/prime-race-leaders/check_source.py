"""Optional audit of one upstream target file. No network access is used."""
import hashlib
from pathlib import Path
import sys

path = Path(sys.argv[1])
data = path.read_bytes()
expected = "7192667d9446d5714487fb3907e57df3184e74b949f0810ab0477fc7f0b54e1d"
if hashlib.sha256(data).hexdigest() != expected:
    raise SystemExit("Different file or revision.")
lines = data.decode().splitlines()
for number, prefix in [(22055, "structure Riemann "), (22064, "def GrandRiemannIsobaric "),
                       (37634, "theorem riemann_hypothesis_standard_and_pairs ")]:
    if not lines[number-1].startswith(prefix):
        raise SystemExit(f"Unexpected declaration at line {number}.")
    print(number, prefix.strip())
if ":= sorry" not in lines[37637-1]:
    raise SystemExit("Unexpected theorem ending.")
print("Pinned challenge targets located. No proof was checked.")
