"""Finite checks for the congruent ball manuscript. Python 3.8+, standard library.

Tiny fields test the identities with p chosen separately. The parameter tests
use exactly the prime rule in the manuscript. The proof uses no finite search.
"""
from collections import Counter
from itertools import combinations, product
from math import comb, isqrt


def weight(v):
    return bin(v).count("1")


def hamming(x, y):
    return sum(i != j for i, j in zip(x, y))


def alphabet(n):
    m = 2**n
    modulus = (0, 0b11, 0b111, 0b1011)[n]  # X+1, X^2+X+1, X^3+X+1

    def multiply(x, y):
        z = 0
        while y:
            if y & 1:
                z ^= x
            y >>= 1
            x <<= 1
            if x >= m:
                x ^= modulus
        return z

    mult = [[multiply(x, y) for y in range(m)] for x in range(m)]
    assert all(sorted(row) == list(range(m)) for row in mult[1:])

    def evaluate(f, x):
        result = 0
        for c in reversed(f):
            result = mult[x][result] ^ c
        return result

    symbols = list(product(range(m), repeat=n + 1))
    graph = {f: sum(1 << (m * x + evaluate(f, x)) for x in range(m)) for f in symbols}
    assert len(set(graph.values())) == m ** (n + 1)
    assert all(weight(v) == m for v in graph.values())
    h = comb(m, n)
    assert h * n**n >= m**n

    # Compute all n-subset products by multiplication independently of
    # evaluation. Index each contact difference by its unique direction.
    directions = {}
    for roots in combinations(range(m), n):
        poly = [1]
        for a in roots:
            poly = [mult[a][c] ^ d for c, d in zip(poly + [0], [0] + poly)]
        for r in range(1, m):
            diff = tuple(mult[c][r] for c in poly)
            assert diff not in directions
            directions[diff] = tuple(poly)
    assert len(directions) == h * (m - 1)

    # All ordered pairs for m=2,4. For m=8 test all differences from each
    # of eight starting points.
    for a in symbols[::1 if m <= 4 else len(symbols) // 8]:
        for b in symbols:
            if a != b:
                delta = tuple(i ^ j for i, j in zip(a, b))
                distance = weight(graph[a] ^ graph[b])
                assert distance >= 2 * (m - n)
                assert (distance == 2 * (m - n)) == (delta in directions)
    print(f"F_{m}: {len(graph)} symbols, {h} directions, {len(directions)} contacts per symbol")
    return graph, directions


def product_incidence():
    # Degree 1 over F_2, p=2. Enumerate all products of three lines.
    graph, directions = alphabet(1)
    symbols = sorted(graph)
    words = list(product(range(len(graph)), repeat=3))
    lines = []
    for i, j in combinations(range(len(graph)), 2):
        if tuple(a ^ b for a, b in zip(symbols[i], symbols[j])) in directions:
            lines.append((i, j))
    assert len(lines) == 4
    vertex_hits = Counter()
    edge_hits = Counter()
    for triple in product(lines, repeat=3):
        box = list(product(*triple))
        vertex_hits.update(box)
        for x, y in combinations(box, 2):
            if hamming(x, y) == 2:
                edge_hits[(x, y)] += 1
    assert all(vertex_hits[x] == 2**3 for x in words)
    assert all(hits == 2 ** (3 - 2) for hits in edge_hits.values())
    for x, y in combinations(words, 2):
        distance = sum(weight(graph[symbols[i]] ^ graph[symbols[j]]) for i, j in zip(x, y))
        edge = (x, y) in edge_hits
        assert distance >= 2 * hamming(x, y)
        assert edge == (hamming(x, y) >= 2 and distance == 4)
    print(f"Line products: {len(lines)**3} boxes, {len(words)} vertices, {len(edge_hits)} edges")


def local_rank(m, p):
    k = 2 * p - 1
    words = list(product(range(m), repeat=k))
    pivots = {}
    for x in words:
        row = []
        for y in words:
            d = hamming(x, y)
            value = 1
            for j in range(1, p):
                value = value * (d - j) % p
            assert (value != 0) == (x == y or d == p)
            row.append(value)
        for i in range(len(row)):
            if row[i] == 0:
                continue
            if i not in pivots:
                inv = pow(row[i], p - 2, p)
                pivots[i] = [a * inv % p for a in row]
                break
            row = [(a - row[i] * b) % p for a, b in zip(row, pivots[i])]
    bound = sum(comb(k, i) * m**i for i in range(p))
    assert len(pivots) <= bound <= 2**k * m ** (p - 1)
    print(f"Hamming product: M={m}, p={p}, rank {len(pivots)}, upper bound {bound}")


def independent_sets():
    # Exercise deletion and reconstruction on the entire Hamming distance-2
    # graph on [3]^3. Use a toy stopping size of 12. Check the degree
    # condition at every visited step.
    words = list(product(range(3), repeat=3))
    vertices = set(range(len(words)))
    neighbors = [{j for j in vertices if hamming(x, words[j]) == 2} for x in words]

    def enum(available, chosen):
        yield chosen
        while available:
            i = min(available)
            available.remove(i)
            yield from enum(available - neighbors[i], chosen | {i})

    def delete(chosen):
        a = vertices.copy()
        t = set()
        while len(a) >= 12:
            v = max(a, key=lambda i: (len(a & neighbors[i]), -i))
            assert len(a & neighbors[v]) >= 2
            a.remove(v)
            if v in chosen:
                t.add(v)
                a -= neighbors[v]
        return t, a

    count = largest = 0
    records = set()
    for chosen in enum(vertices.copy(), set()):
        t, a = delete(chosen)
        assert chosen <= t | a and t <= chosen
        assert delete(t) == (t, a)
        assert len(t) <= len(words) // 2 and len(a) < 12
        count += 1
        largest = max(largest, len(chosen))
        records.add(tuple(sorted(t)))
    print(f"Record reconstruction: {count} independent sets, maximum {largest}, {len(records)} records")


def parameters():
    # p*(log_2 n + 5) <= n iff (32*n)^p <= 2^n. Integer comparisons
    # avoid rounding at the boundary.
    for n in (20, 32, 64, 128, 256, 512, 1024, 2048, 4096):
        m = 2**n
        p = max(j for j in range(2, n + 1)
                if (32 * n)**j <= m and all(j % a for a in range(2, isqrt(j) + 1)))
        k = 2 * p - 1
        assert m > 2 * p * n
        assert n * p > k + 4
        # log_2(N+1) <= 1+n(n+1)k. Compare the upper bound for
        # t*log_2(N+1)/(tau*L) to 2^(-2np).
        assert (1 + n * (n + 1) * k) * 16 <= (1 << (n * p + n))
        if n <= 128:
            h = comb(m, n)
            q = m ** (n + 1)
            assert (16 * m**p * q ** (p - 1)) << (3 * n * p + n - 4) <= h**p
        print(f"Parameters: n={n}, p={p}, log_2(t/(tau L)) <= {4-3*n*p-n}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled.")
    product_incidence()
    alphabet(2)
    alphabet(3)
    for pair in ((2, 2), (4, 2), (2, 3), (3, 3)):
        local_rank(*pair)
    independent_sets()
    parameters()
