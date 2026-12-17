"""Exhaustive checks of rounding over empty, full and intermediate sets."""
from itertools import combinations, product
from math import comb

for a in range(2, 10):
    pairs = 0
    for status in product(range(3), repeat=a):
        X, Y = ({i for i, t in enumerate(status) if t == s} for s in (1, 2))
        def pick(A):
            return 0 if not A else 1 if len(A) == a else min(A)
        if len(X) + len(Y) == a:
            pairs += 1
            assert pick(X) != pick(Y)
    assert pairs == 2**a
    print("independence", a, "saturated splits", pairs)
colors = [f for f in product(range(5), repeat=5)
          if all(f[x] != f[(x+2)%5] for x in range(5))]
assert min(len(set(f)) for f in colors) == 3
assert all(set(x) & set(y) for x in colors for y in colors)
print("pentagon maps", len(colors), "disjoint pairs 0")
for k in range(2, 7):
    n = 2*k+3
    layers = list(map(set, combinations(range(n), k)))
    for i in range(n):
        assert sum(i in A for A in layers) == comb(n-1, k-1)
    for A in layers:
        assert sum(A.isdisjoint(B) for B in layers) == comb(k+3, k)
    print("Kneser", n, k, "vertices", len(layers))
