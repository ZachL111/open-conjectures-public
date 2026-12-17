"""Exact small-instance checks of witness extension and trace inequalities."""
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, product


def closed(family):
    return all(x | y in family for x, y in combinations(family, 2))


def members(bits):
    return [1 << i for i in range(bits.bit_length()) if bits >> i & 1]


def subsets(bits):
    x = bits
    while True:
        yield x
        if x == 0:
            return
        x = (x - 1) & bits


def solve(equations):
    """Solve a square system over the rationals, skipping singular matrices."""
    m = [list(map(Fraction, row)) for row in equations]
    for i in range(len(m)):
        pivot = next((j for j in range(i, len(m)) if m[j][i]), None)
        if pivot is None:
            return None
        m[i], m[pivot] = m[pivot], m[i]
        m[i] = [v / m[i][i] for v in m[i]]
        for j in range(len(m)):
            if i != j:
                m[j] = [v - m[j][i] * p for v, p in zip(m[j], m[i])]
    return [row[-1] for row in m]


@lru_cache(None)
def dual(n, constraints):
    """Check sum w_i = 1, w_i >= 0 and 2 sum w_i N_i >= d."""
    def check(weights):
        return all(sum(a * b for a, b in zip(row, weights)) >= row[-1]
                   for row in constraints)

    if any(check([int(i == j) for i in range(n)]) for j in range(n)):
        return True
    axes = [tuple(int(i == j) for i in range(n)) + (0,) for j in range(n)]
    for tight in combinations(axes + list(constraints), n - 1):
        w = solve([(1,) * (n + 1), *tight])
        if w and min(w) >= 0 and check(w):
            return True
    return False


def traces(f, universe, s):
    outside = members(universe ^ s)
    fiber = {}
    for x in f:
        fiber.setdefault(x & s, []).append(x ^ (x & s))
    sizes = {t: len(rows) for t, rows in fiber.items()}
    keys = sorted(sizes)
    rows = {t: tuple(2 * sum(bool(x & i) for x in fiber[t]) for i in outside)
            for t in keys}
    strict = chains = 0
    if all(sizes[t] > sizes[r] for t, r in combinations(keys, 2) if t | r == r):
        assert dual(len(outside), tuple(rows[t] + (sizes[t],) for t in keys))
        strict += 1
    for length in range(1, s.bit_count() + 2):
        for chain in combinations(keys, length):
            if not all(t | r == r for t, r in zip(chain, chain[1:])):
                continue
            if not any(fiber[chain[0]]):
                continue
            d = sizes[chain[0]]
            inequalities = []
            for t in chain:
                d = min(d, sizes[t])
                inequalities.append(rows[t] + (d,))
            assert dual(len(outside), tuple(inequalities))
            chains += 1
    return strict, chains


def run(n):
    u = (1 << n) - 1
    families = blocks = cuts = strict = chains = 0
    for code in range(1 << u):
        f = {i for i in range(u) if code >> i & 1} | {u}
        if not closed(f):
            continue
        families += 1
        freq = sorted([sum(bool(x & i) for x in f) for i in members(u)], reverse=True)
        assert freq[0] * 2 >= len(f)
        if n >= 2:
            assert 2 * freq[1] >= min(len(f), 2 * (len(f) - freq[0]))
            assert freq[0] + freq[1] >= len(f)
        for s in subsets(u):
            if u == s:
                continue
            blocks += 1
            a0 = {x for x in f if not x & s}
            b0 = {x for x in f if x & s == s}
            a, b = len(a0), len(b0)
            points = members(u ^ s)
            assert any(sum(bool(x & i) for x in b0) * a >=
                       min(a, b) * sum(not x & i for x in a0) for i in points)
            if s and b >= a >= 2:
                g = a0 | set(sorted(b0, key=lambda x: (x.bit_count(), x))[-(a - 1):])
                assert closed(g) and len(g) == 2 * a - 1 < len(f)
                assert all(sum(bool(x & i) for x in g) == a - 1 for i in members(s))
                assert any(sum(bool(x & i) for x in g) >= a for i in points)
                cuts += 1
            p, q = traces(f, u, s)
            strict += p
            chains += q
    print(f"n={n}: families={families}, proper blocks={blocks}, odd cuts={cuts}, "
          f"strict trace tests={strict}, chain tests={chains}")


def test_mixing():
    # Two incomparable middle sections and a smaller join, plus the bottom.
    # A 6-row base; all sections are upsets in the 3-cube.
    fibers = {0: set(range(2, 8)), 1: set(range(4, 8)),
              2: {2, 3, 6, 7}, 3: {6, 7}}
    assert all(x | y in fibers[s | t] for s, t in product(fibers, repeat=2)
               for x in fibers[s] for y in fibers[t])
    # Small private label cubes. Each trace can use every earlier block.
    support = {0: 0, 1: 1, 2: 2, 3: 7}
    labels = {t: set(subsets(b)) for t, b in support.items()}
    for s, t in product(labels, repeat=2):
        assert all(x | y in labels[s | t] for x in labels[s] for y in labels[t])
    h = {(x, y, label) for s in labels for x, y in product(fibers[s], repeat=2)
         for label in labels[s]}
    assert all(tuple(x | y for x, y in zip(a, b)) in h for a, b in combinations(h, 2))
    print(f"Four traces, two incomparable middle sections, square product: {len(h)} rows")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    for dim in range(1, 5):
        run(dim)
    test_mixing()
