"""Verify the directional certificate in Python 3. Use --full to regenerate the input."""
from collections import Counter

from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent


def build(name, root):
    path = root / name
    subprocess.run(["g++", "-O3", "-march=native", "-std=c++17",
                    str(HERE / (name + ".cpp")), "-o", str(path)], check=True)
    return path


def regenerate(root):
    """The four slice enumerations of Signed votes, with an output stream."""
    expected = {
        "three": {81: 9, 80: 49, 79: 1423, 78: 23862, 77: 551455, 76: 13113972},
        "two": {76: 843492}, "few": {76: 29716}, "special": {}
    }
    shutil.copyfile(HERE / "table.txt", root / "table.txt")
    files = []
    for name, sizes in expected.items():
        lines = subprocess.check_output([build(name, root)], cwd=root, text=True)
        counts = {int(q[0]): int(q[1]) for q in map(str.split, lines.splitlines())}
        if counts != sizes:
            raise ValueError((name, counts))
        print(name, counts, flush=True)
        weak = root / "weak.bin"
        if weak.exists():
            target = root / (name + ".bin")
            weak.rename(target)
            files.append(target)
    return files


def reduce(root, files):
    shutil.copyfile(HERE / "table.txt", root / "table.txt")
    subprocess.run([build("reduce", root), *files], cwd=root, check=True)
    if (root / "joins.txt").read_bytes() != (HERE / "joins.txt").read_bytes():
        raise ValueError("Regenerated join pairs differ")
    return (root / "reduced.txt").read_bytes()


def check(raw):
    from itertools import permutations, product
    lines = iter(raw.decode().splitlines())
    count = int(next(lines))
    opp = {}
    for i in range(1, count + 1):
        k, t, *bits = map(int, next(lines).split())
        assert k == i and len(bits) == 9 and all(0 <= b < 512 for b in bits)
        opp[k] = t
    assert all(opp[opp[k]] == k for k in opp)
    triples, mx = [], Counter()
    for line in lines:
        n, *q = map(int, line.split())
        assert 76 <= n <= 81 and len(q) == 27
        triple = tuple(tuple(k for k in q[i:i+9] if k) for i in (0, 9, 18))
        for row in triple:
            for k in row:
                mx[k] = max(mx[k], n - 75)
        triples.append((n, triple))
    print("Normalized labels", count)
    print("Triples with a retained label by size", sorted(Counter(n for n, t in triples).items()))
    assert set(mx) == set(opp)
    cap = max(sum(mx[opp[k]] for row in t for k in row) for n, t in triples if n >= 77)
    print("Largest total opposing excess for a slice of size at least 77", cap)
    assert cap <= 2
    assert all(sum(bool(r) for r in t) <= 1 for n, t in triples if n >= 77)
    print("Heavy slices have at most one nonempty row")
    # Optional structural corollaries. A pair (i,j) is available in
    # two rows when the third row has a margin at least eight.
    pairs = set()
    for line in (HERE / "joins.txt").read_text().splitlines():
        i, j = map(int, line.split())
        pairs.add((i, j))
    edges = {(i, opp[j]) for i, j in pairs} | {(j, opp[i]) for i, j in pairs}
    keep = edges
    lengths = [len(keep)]
    for _ in range(3):
        sources = {a for a, b in keep}
        keep = {(a, b) for a, b in keep if b in sources}
        lengths.append(len(keep))
    assert not keep
    print("Join pairs", len(pairs), "arc counts under deletion", lengths)
    assert opp[228] == 219
    for n, triple in triples:
        slots = sorted(k for row in triple for k in row)
        if n >= 78:
            assert n == 78 and slots == [228]
        if 219 in slots:
            assert n == 76 and slots == [219]
    print("Isolated retained slots at sizes 78 and 76 verified")

    weights = {}
    for line in (HERE / "weights.txt").read_text().splitlines():
        name, a, b, *w = line.split()
        assert len(w) == count
        weights[name, int(a), int(b)] = [0] + list(map(int, w))
    cases = ("33", "123", "1122", "1113")
    for name in cases:
        p = list(map(int, name))
        lower = {}
        for a in sorted(set(p)):
            others = p.copy()
            others.remove(a)
            for b in others:
                w = weights[name, a, b]
                r = weights[name, b, a]
                assert all(w[k] == -r[opp[k]] for k in opp)
            values = []
            for n, triple in triples:
                if n != 76:
                    continue
                for rows in permutations(triple):
                    if any(len(u) < b for u, b in zip(rows, others)):
                        continue
                    val = 0
                    for u, b in zip(rows, others):
                        w = weights[name, a, b]
                        val += sum(sorted(w[k] for k in u)[:b])
                    values.append(val)
            lower[a] = min(values)
        total = sum(a * lower[a] for a in p)
        print("Pattern", name, "minima", lower, "total", total)
        assert total > 0

    # After removing the possibility of a heavy slice, select three
    # light slices per direction. Enumerate every possible color count.
    def contains(counts, pattern):
        p = list(map(int, pattern))
        return all(a >= b for a, b in zip(sorted(counts), [0] * (4 - len(p)) + p))
    for pos in product(range(4), repeat=4):
        neg = [3 - a for a in pos]
        assert any(contains(c, p) for c in (pos, neg) for p in cases)
    print("All 256 color count vectors excluded")
    assert 2 * 339 == 9 * 75 + 3
    print("Upper bounds", 338, (9 * 338) // 2)


def main():
    if not __debug__:
        raise RuntimeError("Assertions required")
    reduction = HERE / "rows.txt"
    if len(sys.argv) == 1:
        check(reduction.read_bytes())
        return
    if sys.argv[1:] != ["--full"]:
        raise SystemExit(__doc__)
    with tempfile.TemporaryDirectory() as temp:
        root = Path(temp)
        raw = reduce(root, regenerate(root))
        if raw != reduction.read_bytes():
            raise ValueError("Regenerated rows differ from reduction")
        check(raw)


if __name__ == "__main__":
    main()
