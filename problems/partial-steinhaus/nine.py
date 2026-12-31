"""Exact verification of a 9-partial Steinhaus set, no external dependencies."""
from itertools import combinations, permutations, product
from collections import Counter

GENERATORS = (
    (0,0,0), (0,0,1), (0,0,38), (0,0,12), (0,0,4),
    (0,46,46), (0,64,65), (0,19,57), (0,10,31), (0,2,2),
    (0,38,57), (0,65,4), (0,75,75), (0,30,13), (0,67,67),
    (64,64,64), (1,1,2), (73,73,12), (46,46,58), (46,29,29),
    (46,74,21), (37,74,22), (1,39,39), (10,30,40), (19,31,31),
    (2,2,2), (38,38,48), (20,20,40), (65,48,48), (47,12,58),
    (29,22,22), (66,66,66), (12,12,31), (48,49,49), (4,4,4),
)

def points(seeds=GENERATORS):
    return {tuple(u % 81 for u in x)
            for z in seeds for y in permutations(z)
            for x in product(*((t, -t) for t in y))}

def main():
    pts = points()
    assert len(pts) == len({tuple(t % 9 for t in x) for x in pts}) == 729
    sizes = Counter(len(points([g])) for g in GENERATORS)
    assert sizes == {1:1, 6:4, 8:4, 12:4, 24:18, 48:4}
    hist = Counter(sum((s-t)**2 for s,t in zip(x,y)) % 81
                   for x,y in combinations(pts, 2))
    assert sum(hist.values()) == 265356 and not hist[0]
    assert sum(hist[i] for i in range(0,81,9)) == 35721
    print("729 residues, 265356 pairs, 35721 hits modulo 9, 0 modulo 81.")
    print("Seed orbit counts", sorted(sizes.items()))

if __name__ == "__main__":
    main()
