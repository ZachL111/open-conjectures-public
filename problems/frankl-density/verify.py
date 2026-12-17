"""Finite checks for 'A density gap for union-closed families'. Python 3.10+."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations
from math import comb


@lru_cache(None)
def F(x):
    """Twice the Takagi series, exact on rationals by eventual periodicity."""
    x = Q(x)
    seen = {}
    total, weight = Q(0), Q(2)
    while x not in seen:
        seen[x] = (total, weight)
        total += weight * min(x, 1 - x)
        weight /= 2
        x = (2 * x) % 1
    prefix, start = seen[x]
    return prefix + (total - prefix) / (1 - weight / start)


def g(x):
    return F(x) + 2 * min(x, 1 - x)


def contacts():
    for k in range(41):
        c = Q(7 * (1 << k) + 1, 24 << k)
        d = Q(10 * (1 << k) - 1, 24 << k)
        assert c + d == Q(17, 24) and d - c == Q(1, 8) - Q(1, 12 << k)
        assert g(c) + g(d) == 4
        assert sum(v.denominator.bit_count() == 1 for v in (c, d)) == 1
    print("Exact profile contacts k=0..40 verified")
    step = Q(1, 3 << 10)
    samples = 0
    for c in (Q(7, 24) + j * step for j in range(193)):
        d = Q(17, 24) - c
        assert g(c) + g(d) >= 4
        if g(c) + g(d) == 4 and d - c < Q(1, 8):
            assert Q(1, 12) / (Q(1, 8) - d + c) in [1 << k for k in range(20)]
        samples += 1
    print(f"Threshold comparison checked at {samples} rational grid points")
    grid = 3 << 10
    profile = [g(Q(j, grid)) for j in range(grid//2)]
    cases = 0
    for i in range(7*grid//24, grid//2):
        for j in range(max(i, 17*grid//24-i), min(i+grid//8, grid//2)):
            assert profile[i] + profile[j] >= 4
            if profile[i] + profile[j] == 4:
                assert i % 3 == 0 or j % 3 == 0  # dyadic on this grid
            cases += 1
    print(f"Full profile comparison: {cases} rational grid pairs")
    cases = 0
    for a in range(256):
        for t in range(min(2 * a, 256) + 1):
            x, y = Q(2*a-t, 1024), Q(2*a+t, 1024)
            assert 2*(y-x)+g(x)+g(y) >= 2*g(Q(a, 512))
            cases += 1
    print(f"Two-coordinate scalar comparisons: {cases}")


def constants():
    m = Q(7, 24)
    top = m*m - Q(1, 16)
    extra = Q(1, 4) - 2*m*m - Q(1, 24)**2
    assert top == Q(13, 576) and extra == Q(5, 64)
    p = 1 + extra/top
    cap = 64*top*p
    threshold = p - Q(1, 5)
    assert p == Q(58, 13)
    for k in (6, 8):
        assert 2*(comb(k, 2)+8*cap) / (9*(k-2)) < threshold
    assert 45 * cap / 16 < threshold**2
    assert (12+8*(cap+1))/9 < 2*threshold
    assert (30+8*(cap+12))/9 < 5*threshold
    assert (30+24*cap)/9 < 5*threshold
    assert 32*top + 32*(Q(7, 64)-Q(11, 144)) == Q(16, 9)

    def h(r):
        return (32*r - 1)*(1+extra/r) + Q(16, 9) + Q(1, 5)

    assert h(Q(19, 1000)) < 0 and h(top) == Q(48, 65)
    upper = 4*h(top)**3/432
    assert upper < Q(19, 5000)
    print(f"Appendix arithmetic verified, including {upper} < 19/5000")


def cube(n):
    size = 1 << n
    full = size - 1
    directions = [1 << j for j in range(n)]
    domain = range(size)
    def boundary(rows):
        return sum(1 for x in rows for d in directions if (x ^ d) not in rows)
    def biases(rows):
        return [2*sum(bool(x & d) for x in rows) - len(rows) for d in directions]

    if n <= 4:
        local = balanced = 0
        for mask in range(1 << size):
            rows = {x for x in domain if (mask >> x) & 1}
            rev = {x ^ full for x in rows}
            C, D = rows & rev, rows | rev
            bd, single = boundary(rows), biases(rows)
            assert 2*bd >= boundary(C)+boundary(D)
            if not any(single) and 2*bd == boundary(C)+boundary(D):
                balanced += 1
                # Check the edge equality mechanism of Lemma 5.
                for x in D-C:
                    for d in directions:
                        if (x ^ d) in D-C:
                            assert (x in rows) == ((x ^ d) in rows)
            if any((x | y) not in rows for x, y in combinations(rows, 2)
                   if (x ^ y).bit_count() <= 3):
                continue
            local += 1
            shadow = {x | d for x in rows for d in directions} - rows
            assert bd - sum(single) == 2*len(shadow) <= size
            if 2*len(shadow) == size:
                assert all(any((x ^ d) in shadow for d in directions)
                           for x in domain if x not in shadow)
                if not any(single) and all((x | y) in rows
                                           for x, y in combinations(rows, 2)):
                    assert any(all(bool(x & i) == bool(x & j) for x in rows)
                               for i, j in combinations(directions, 2))
        print(f"n={n}: {1<<size} families, {local} locally closed, "
              f"{balanced} balanced with edge equality")

    checked = optimal = faces = 0
    for mask in range(1 << (size//2)):
        rows = {x for x in range(size//2) if mask >> x & 1}
        rows |= {x ^ full for x in rows}
        if not 0 < 2*len(rows) < size:
            continue
        checked += 1
        lhs = 2*boundary(rows)
        rhs = size*g(Q(len(rows), size))
        assert lhs >= rhs
        if lhs != rhs:
            continue
        optimal += 1
        for i, j in combinations(directions, 2):
            mixed = [int((x|i|j) in rows) + int(x in rows)
                     - int((x|i) in rows) - int((x|j) in rows)
                     for x in domain if x & (i|j) == 0]
            if 4*abs(sum(mixed)) <= size:
                faces += 1
                assert set(mixed) <= {0, 1} or set(mixed) <= {-1, 0}
                assert sum(mixed) or not any(mixed)
    print(f"n={n}: {checked} antipodal families in (0,1/2), {optimal} "
          f"optimal, {faces} mixed-derivative tests")


def tribes():
    for block, count, free in ((1, 2, 1), (2, 3, 2), (3, 4, 0)):
        bits = block*count + free
        blocks = [((1<<block)-1) << (block*i) for i in range(count)]
        rows = [x for x in range(1<<bits) if any(x & y == y for y in blocks)]
        assert Q(len(rows), 1<<bits) == 1-(1-Q(1, 1<<block))**count
        prescribed = Q(2, 1<<block) * (1-Q(1, 1<<block))**(count-1)
        for i in range(bits):
            used = sum(1 for x in rows if x >> i & 1)
            assert Q(2*(2*used-len(rows)), 1<<bits) == (
                prescribed if i < block*count else 0)
    print("Three block-family density and frequency checks passed")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    constants()
    contacts()
    for dimension in range(2, 6):
        cube(dimension)
    tribes()
    print("All finite checks passed")
