"""Exact finite checks for Sharp stability for dense union-closed families."""
from itertools import combinations
from fractions import Fraction


def templates(n):
    space = set(range(1 << n))
    yield space
    for i in range(n):
        yield {x for x in space if not x >> i & 1}
        for j in range(i):
            yield {x for x in space if not (x >> i ^ x >> j) & 1}


def closed(family):
    return all(x | y in family for x, y in combinations(family, 2))


def biases(n, family):
    return [sum(2 * (x >> i & 1) - 1 for x in family) for i in range(n)]


def exhaustive(n):
    size = 1 << n
    dense = balanced = 0
    H = list(templates(n))
    for mask in range(1 << size):
        f = {x for x in range(size) if mask >> x & 1}
        if not closed(f):
            continue
        least = min(sum(not (x in f) and bool(x >> i & 1)
                        for x in range(size)) for i in range(n))
        for j, num, den in ((1, 1, 1), (2, 4, 3), (3, 3, 2)):
            if least >= j:
                assert (size - len(f)) * den >= num * n
        missing = [x for x in range(size) if x not in f]
        maximal = [y for y in missing if all(x == y or x | y != x for x in missing)]
        for order in (maximal, maximal[::-1]):
            restored = [next(y for y in order if x | y == y) for x in missing]
            for i in range(n):
                assert sum(y >> i & 1 for y in restored) <= 4 * sum(x >> i & 1 for x in missing)
        if 3 * mask.bit_count() < size:
            continue
        dense += 1
        b = biases(n, f)
        assert (max(b) <= 0) == (f in H)
        assert max(b) >= 0
        balanced += max(b) == 0
        influences = [sum(x ^ 1 << i not in f for x in f) for i in range(n)]
        J = sum(influences) - sum(b)
        assert J <= min(size, 2 * (size - len(f)))
        for h in H:
            support = [i for i in range(n) if any(x ^ 1 << i not in h for x in h)]
            assert len(support) <= 2
            assert sum(influences[i] - b[i] for i in range(n)
                       if i not in support) <= 4 * len(f ^ h)
    print(f"n={n}, all missing-row and restoration bounds verified")
    print(f"n={n}, union-closed families at density >= 1/3: {dense}, equality: {balanced}")


def down(n, count):
    assert 0 <= count <= 1 << (n - 1)
    small = set(range(count))
    for x in small:
        for i in range(n):
            assert x & ~(1 << i) in small
    return small


def example(n, count):
    size = 1 << n
    full = size - 1
    if 4 * count >= 3 * size:
        return set(range(size)) - down(n, size - count)
    if 2 * count > size:
        return set(range(size // 2)) | {x ^ full for x in down(n - 1, count - size // 2)}
    r = (count + 1) // 2
    a = set(range(size // 4))
    if len(a) > r:
        a -= down(n - 2, len(a) - r)
    f = {4 * x + i for x in a for i in (0, 3)}
    if count % 2:
        f.remove(min(f))
    return f


def all_sizes(n):
    size = 1 << n
    checks = 0
    H = list(templates(n))
    for count in range((size + 2) // 3, size + 1):
        f = example(n, count)
        assert len(f) == count and size - 1 in f
        assert closed(f)
        assert min(len(h ^ f) for h in H) == min(abs(count - size // 2), size - count)
        checks += 1
    print(f"n={n}, exact size constructions checked: {checks}")


def blocks():
    checks = 0
    # Dyadic p=2^-s and N=2^a, so log_2(N/p)=a+s is integral.
    for a in range(7, 14):
        n = 1 << a
        for s in range(1, n // 16 - a + 1):
            ell = a + s
            k = ell - ((4 * ell - 1).bit_length())
            b = n // k
            p = Fraction(1, 1 << s)
            q = Fraction(1, 1 << k)
            assert 1 <= k <= ell and 4 * p * ell / n <= q < 8 * p * ell / n
            assert b * q >= 2 * p
            assert 1 - (1 - q) ** b >= p
            checks += 1
    print(f"Exact block parameter and coverage checks: {checks}")


def thresholds():
    checks = 0
    for k in range(9, 129):
        for j, target in enumerate((k+1, k+1+k//2, 2*k), 1):
            omissions = []
            for group, pts in enumerate((list(range(4)), list(range(4, k-1)))):
                # Each row omits exactly one of the two special points.
                downset = {frozenset()} | {frozenset([i]) for i in pts}
                if j == 2:
                    edges = list(zip(pts[::2], pts[1::2]))
                    if len(pts) % 2:
                        edges.append((pts[-1], pts[0]))
                elif j == 3:
                    edges = list(zip(pts, pts[1:] + pts[:1]))
                else:
                    edges = []
                downset.update(map(frozenset, edges))
                assert all(a - {i} in downset for a in downset for i in a)
                omissions.extend(a | {k-1+group} for a in downset)
            assert len(set(omissions)) == len(omissions) == target
            assert min(sum(i in a for a in omissions) for i in range(k+1)) == j
            checks += 1
    print(f"Upper threshold omission families checked: {checks}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    for dim in range(2, 5):
        exhaustive(dim)
    for dim in range(2, 10):
        all_sizes(dim)
    blocks()
    thresholds()
