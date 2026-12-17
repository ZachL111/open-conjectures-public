"""Plant exact divisibility hits in the progression resolver and audit small loops."""
from pathlib import Path
from tempfile import TemporaryDirectory
import os
import subprocess
import sys

base = Path(__file__).resolve().parent
source = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else base / "progression.cpp"
src = source.read_text()
guard = "if((2*m*z*z+e)%(s*G)==0){"
if src.count(guard) != 1 or src.count("Count resolve(") != 1:
    raise RuntimeError("progression routine or terminal check changed")
src = src.replace("Count resolve(", "vector<Z> found;\nCount resolve(", 1)
i = src.index(guard)
j = src.index("                }",i)
src = src[:i] + guard + "found.push_back(z);\n" + src[j:]
with TemporaryDirectory() as td:
    output = Path(td) / "positive"
    generated = Path(td) / "positive.cpp"
    generated.write_text("#define main production_entry\n" + src +
                         "\n#undef main\n" + (base / "control.hpp").read_text())
    subprocess.run([os.getenv("CXX", "g++"), "-std=c++17", "-O1", "-fopenmp",
                    "-fsanitize=undefined", "-fno-sanitize-recover=all",
                    str(generated), "-lgmpxx", "-lgmp", "-o", str(output)], check=True)
    subprocess.run([str(output)], check=True)
