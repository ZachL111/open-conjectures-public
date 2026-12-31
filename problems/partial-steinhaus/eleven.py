"""Exact verification of an 11-partial Steinhaus set, no external dependencies."""
from itertools import combinations
from collections import Counter

GENERATORS = (
    (0, 0, 0), (1, 0, 0), (101, 0, 0), (113, 0, 0),
    (114, 0, 0), (104, 0, 0), (45, 0, 12), (24, 0, 56),
    (80, 0, 56), (37, 0, 34), (71, 0, 56), (67, 0, 46),
    (112, 0, 46), (69, 0, 68), (59, 0, 101), (115, 0, 101),
    (100, 0, 14), (57, 0, 69), (25, 0, 58), (92, 0, 47),
    (93, 0, 80), (89, 0, 26), (112, 0, 48), (14, 0, 81),
    (114, 0, 15), (82, 0, 4), (100, 0, 104), (2, 0, 16),
    (80, 0, 104), (92, 0, 16), (104, 0, 16), (36, 12, 89),
)

def points(seeds=GENERATORS):
    pts = set(seeds)
    todo = list(pts)
    while todo:
        x, y, z = todo.pop()
        a = 61 * (x + 37*y + 36*z)
        for q in [(y, z, x), (-x, y, z), (x-a, y-37*a, z-36*a)]:
            t = tuple(s % 121 for s in q)
            if t not in pts:
                pts.add(t)
                todo.append(t)
    return pts

def main():
    pts = points()
    residues = {tuple(s % 11 for s in q) for q in pts}
    assert len(pts) == len(residues) == 1331
    hist = Counter(((a-d)**2 + (b-e)**2 + (c-f)**2) % 121
                   for (a,b,c), (d,e,f) in combinations(pts, 2))
    assert sum(hist.values()) == 885115 and not hist[0]
    assert sum(hist[i] for i in range(0,121,11)) == 79860
    sizes = Counter(len(points([g])) for g in GENERATORS)
    assert sizes == {1:1, 12:5, 20:5, 30:5, 60:15, 120:1}
    print("1331 residues, 885115 pairs, 79860 hits modulo 11, 0 modulo 121.")
    print("Seed orbit counts", sorted(sizes.items()))

if __name__ == "__main__":
    main()
