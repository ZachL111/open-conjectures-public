"""A separate integer check of the cells, Python >= 3.10."""
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product
from math import gcd


def dot(u, v):
    return sum(x*y for x, y in zip(u, v))


def det3(u, v, w):
    return (u[0]*(v[1]*w[2]-v[2]*w[1]) +
            u[1]*(v[2]*w[0]-v[0]*w[2]) +
            u[2]*(v[0]*w[1]-v[1]*w[0]))


def rays(v, scores):
    # A pointed full-dimensional cone in R^4. On an extreme ray
    # at least three independent score differences must vanish.
    rows = [tuple(x-y for x, y in zip(v, other)) for other in scores if other != v]
    found = set()
    for triple in combinations(rows, 3):
        normal = tuple((-1)**j*det3(*(r[:j]+r[j+1:] for r in triple)) for j in range(4))
        g = gcd(*normal)
        if not g:
            continue
        for sign in (-1, 1):
            x = tuple(sign*t//g for t in normal)
            if all(dot(x, r) >= 0 for r in rows):
                found.add(x)
    return sorted(found)


def min_squared_cosine(points):
    minimum = Fraction(1)
    for u, v in combinations_with_replacement(points, 2):
        p = dot(u, v)
        assert p > 0
        minimum = min(minimum, Fraction(p*p, dot(u, u)*dot(v, v)))
    return minimum


def main():
    scores = [(0, 0, 0, 23), (15, 15, 15, 0), (21, 0, 0, 16)]
    scores += [(15, *x, 0) for x in product((-15, 15), repeat=2) if x != (15, 15)]
    scores += [tuple(s*int(i == j) for j in range(3)) + (16,)
               for s in (-21, 21) for i in range(3) if (i, s) != (0, 21)]
    assert len(scores) == len(set(scores)) == 11
    full = scores + [tuple(-x for x in s) for s in scores]
    for v in scores:
        assert max(dot(v, w) for w in full if w != v) < dot(v, v)
        points = rays(v, full)
        n = len(points)
        q = min_squared_cosine(points)
        expected = {23: (8, Fraction(1, 4)), 0: (14, Fraction(4**2, 29**2)), 16: (16, Fraction(81**2, 593**2))}
        print(f"{str(v):18}  rays {n:2}   minimum squared cosine {q}")
        assert (n, q) == expected[v[-1]]
    print("All 11 cells checked, including all ties.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Keep assertions enabled.")
    main()
