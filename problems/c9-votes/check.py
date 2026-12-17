"""Build and replay all cases. Usage: python3 check.py [worker_count]."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import os
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
JOBS = int(sys.argv[1]) if len(sys.argv) == 2 else min(4, os.cpu_count() or 1)
if JOBS < 1 or len(sys.argv) > 2:
    raise SystemExit(__doc__)


def run_case(name, directory, workers):
    program = str(Path(directory) / name)
    subprocess.run(["g++", "-std=c++17", "-O3", "-march=native",
                    name + ".cpp", "-o", program], cwd=ROOT, check=True)

    def part(i):
        return subprocess.check_output([program, str(workers), str(i)],
                                       cwd=ROOT, text=True)

    table = {}
    with ThreadPoolExecutor(workers) as pool:
        for output in pool.map(part, range(workers)):
            for line in output.splitlines():
                n, count, score, right, opposite, peak = map(int, line.split())
                c, s, r, o, p = table.get(n, (0, 2700, 18, 0, 0))
                table[n] = (c + count, min(s, score), min(r, right),
                            max(o, opposite), max(p, peak))
    yield name
    if not table:
        yield "no leaves"
    for size in sorted(table, reverse=True):
        yield " ".join(map(str, (size, *table[size])))


def main():
    transcript = ["size leaves min_abs_vote min_expected max_opposite peak"]
    with tempfile.TemporaryDirectory() as directory:
        for name in ("three", "two", "few", "special"):
            for row in run_case(name, directory, JOBS):
                print(row, flush=True)
                transcript.append(row)
    if "\n".join(transcript) + "\n" != (ROOT / "verify.txt").read_text():
        raise SystemExit("Transcript mismatch")
    print("All cases match.")


if __name__ == "__main__":
    main()
