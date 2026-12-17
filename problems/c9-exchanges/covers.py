"""Check all fractional covers and the finite reduction, using only integers."""
from itertools import product
from pathlib import Path

if not __debug__:
    raise SystemExit("Run without -O")


def sigma(p):
    x, y, z = p
    return (x + 2*y + 4*z) % 9


def add(a, b):
    return tuple((x + y) % 9 for x, y in zip(a, b))


def sub(a, b):
    return tuple((x - y) % 9 for x, y in zip(a, b))


def rotate(p):
    x, y, z = p
    return (-z % 9, x, y)


def bits(S, base):
    return sum(1 << base.index(p) for p in S)


def subset(b, base):
    return {p for i, p in enumerate(base) if b & (1 << i)}


def put(mark, holes):
    # x -> x - h, or x -> v + h - x, preserves B and the cube geometry.
    for h in H:
        mark[bits({sub(p, h) for p in holes}, B)] = 1
        mark[bits({sub(add(v, h), p) for p in holes}, B)] = 1


def upward(mark):
    for i in range(18):
        bit = 1 << i
        for t in range(1 << 18):
            if t & bit and mark[t ^ bit]:
                mark[t] = 1


W = list(product(range(9), repeat=3))
P = [p for p in W if not sigma(p)]
H = [p for p in P if all(a % 3 == 0 for a in p)]
v = (1, 0, 2)
B = H + [add(p, v) for p in H]
assert len(H) == 9 and len(set(B)) == 18
X = [p for p in W if sigma(p)]
nbrs = {x: {add(x, d) for d in product((-1, 0, 1), repeat=3)
            if sigma(add(x, d)) == 0} for x in X}
assert {len(t) for t in nbrs.values()} == {3, 4}

cliques = []
for p in P:
    for e in product((-1, 1), repeat=3):
        cells = {add(p, d) for d in product(*[(0, a) for a in e])}
        assert len(cells) == 8 and cells & set(P) == {p}
        cliques.append(cells - {p})

strict = bytearray(1 << 18)
strong = bytearray(1 << 18)
lines = Path(__file__).with_name("covers.txt").read_text().splitlines()
assert any(line.startswith("50929 ") for line in lines)
for line in lines:
    b, den, *weights = map(int, line.split())
    assert 0 < b < (1 << 18) and den > 0
    assert len(weights) == 648 and min(weights) >= 0
    assert all(sum(weights[i:i+8]) == den for i in range(0, 648, 8))
    score = dict.fromkeys(X, 0)
    for c, w in zip(cliques, weights):
        for x in c:
            score[x] += w
    holes = subset(b, B)
    minimum = min(score[x] for x in X if not (nbrs[x] & holes))
    assert minimum > den
    if b == 50929:
        assert 81 + sum(not (t & holes) for t in nbrs.values()) == 513
    put(strict, holes)
    if 100*minimum > 109*den:
        put(strong, holes)

print("rational covers", len(lines))
upward(strict)
upward(strong)
assert all(strong[b] for b in range(1 << 18) if b.bit_count() >= 16)
print("strong covers for every 16-subset of B")

# Rotate the six neighboring cosets in turn onto v+H.
directions = []
w = v
for _ in range(6):
    directions.append(frozenset(add(h, w) for h in H))
    w = rotate(w)
assert len(set(directions)) == 6 and all(not d.intersection(H) for d in directions)
worst = [0] * 10
for a in range(512):
    n = a.bit_count()
    total = 3*n  # centre plus the two cosets outside these six
    A = subset(a, H)
    for _ in range(6):
        low = bits(A, H)
        # Including zero in the maximum is safe even if no neighbor is viable.
        total += max([0] + [b.bit_count() for b in range(512)
                            if b.bit_count() <= n and not strict[low | (b << 9)]])
        A = {rotate(p) for p in A}
    worst[n] = max(worst[n], total)
print("bounds by largest coset", *worst)
assert max(worst) <= 45
