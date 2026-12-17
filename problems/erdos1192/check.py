"""Exact finite checks for Thin additive bases with two representation bounds."""
from collections import Counter
from itertools import product

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def add3(a, b, c, n):
    return ((a[0]+b[0]+c[0]) % n, (a[1]+b[1]+c[1]) % n,
            (a[2]+b[2]+c[2]) % n)


def lifts(n, b, slope, shift, p=7):
    w = (1, slope, slope**2)
    return [tuple(x+n*((y+t*z) % p) for x, y, z in zip(b, shift, w))
            for t in range(p)]


def seed():
    # One zero of each color, with three different slopes.
    origin = (0, 0, 0)
    return [lifts(1, origin, a, (a+1, 2-a, a*a+3)) for a in (0, 3, 5)]


def test_energy(seed_lists):
    # Check all ordered parent pairs. When the multisets differ, vary
    # one translation that has nonzero coefficient, holding the others fixed.
    hist = {}
    for t in product(range(3), repeat=3):
        hist[t] = Counter(add3(x, y, z, 7) for x, y, z in
                          product(*(seed_lists[b] for b in t)))
    same = different = expected = 0
    for t, u in product(hist, repeat=2):
        a, b = hist[t], hist[u]
        if sorted(t) == sorted(u):
            actual = sum(v*b[k] for k, v in a.items())
            assert actual == 7**(6-len(set(t)))
            same += 1
            expected += actual
        else:
            delta = next(t.count(j)-u.count(j) for j in range(3)
                         if t.count(j) != u.count(j))
            # Translating the first sum relative to the second by delta*z
            # permutes the 343 targets for each first sum.
            shifts = {tuple((delta*x) % 7 for x in z)
                      for z in product(range(7), repeat=3)}
            assert len(shifts) == 343
            total = sum(v*sum(b.values()) for v in a.values())
            assert total == 343*7**3
            different += 1
            expected += total//343
    assert same+different == 3**6
    print("Seed equal/unequal multisets, expected energy", same, different, expected)


def test_second_lift(seed_lists):
    # Use 7 twice. Each palette has at least two labels. Reuse of directions
    # within the same color is necessary at this step.
    old = sum(seed_lists, [])
    base_counts = Counter(add3(x, y, z, 7) for x, y, z in product(old, repeat=3))
    new = []
    for i, palette in enumerate(((0, 1, 2), (3, 4), (5, 6))):
        block = []
        for j, b in enumerate(seed_lists[i]):
            shift = (j*j+i, i*j+j+1, j**3+i*i)
            block.extend(lifts(7, b, palette[j % len(palette)], shift))
        new.append(block)
    rainbow = {add3(a, b, c, 49) for a, b, c in product(*new)}
    assert len(rainbow) == 49**3
    points = sum(new, [])
    counts = Counter(add3(a, b, c, 49) for a, b, c in product(points, repeat=3))
    fibers = Counter()
    inc = 0
    for g, value in counts.items():
        parent = tuple(x % 7 for x in g)
        fibers[parent] += value
        inc += (value-base_counts[parent])**2
    assert all(fibers[g] == 7**3*v for g, v in base_counts.items())
    assert sum(v*v for v in counts.values()) == (
        7**3*sum(v*v for v in base_counts.values()) + inc)
    print("Repeated prime, covered targets, squared increments", 7, len(rainbow), inc)


def test_moments():
    # A complete average for r=t=2 and p=5. Moving a shift along its own
    # line only permutes the five scalar parameters. Use the vertical
    # vector as one representative for each coset.
    tests = []
    for i, j in product(range(5), repeat=2):
        tests.append(lambda x, y, i=i, j=j: int(x == i and y == j))
    tests.append(lambda x, y: (x+y*y) % 4)
    group = list(product(range(5), repeat=2))
    for h in tests:
        values = []
        for z, w in group:
            points = [(t, s+t*a) for a, s in ((1, z), (3, w)) for t in range(5)]
            values.append(sum(h((x+u) % 5, (y+v) % 5)
                              for (x, y), (u, v) in product(points, repeat=2)))
        mu = 4*sum(h(*x) for x in group)
        assert sum(values) == 25*mu
        mx = max(h(*x) for x in group)
        for k in range(1, 9):
            bound = mu+(2*k)**2*25*mx
            assert sum(x**k for x in values) <= 25*bound**k
    print("Exact test functions, powers tested", len(tests), 8*len(tests))


def test_transfer(seed_lists):
    N, m = 7, 113
    R, B = N**3, 24
    X = B*R
    assert R < 4*m and m*2 < R
    phi = lambda u: u[0]+N*u[1]+N*N*u[2]
    carry = {N*phi(u) for u in product(range(3), repeat=3)}
    witnesses = {}
    for a, b, c in product(*seed_lists):
        g = phi(add3(a, b, c, N))
        diff = phi(a)+phi(b)+phi(c)-g
        assert diff in carry
        witnesses[g] = (phi(a)-diff, phi(b), phi(c))
    assert len(witnesses) == R
    for factor in range(1, m):
        reps = {factor*g % m: [(factor*h) % m + 4*(j+1)*m
                               for j, h in enumerate(witnesses[g])] for g in range(m)}
        for n in range(X, 2*X):
            a, b, c = reps[n % m]
            j, rem = divmod(n-a-b-c, m)
            assert rem == 0 and 0 <= j <= (2*X+m-1)//m
            assert a < b < c+j*m and a+b+c+j*m == n
    print("Multipliers, targets per multiplier, total", m-1, X, (m-1)*X)


if __name__ == "__main__":
    blocks = seed()
    test_energy(blocks)
    test_second_lift(blocks)
    test_moments()
    test_transfer(blocks)
    print("All finite checks passed.")
