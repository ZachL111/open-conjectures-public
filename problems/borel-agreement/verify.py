#!/usr/bin/env python3
"""Finite checks for Local agreement of sums of Hecke characters.

Python 3.9+ with the standard library. Group elements are tuples of
integers modulo cyclic orders. Evaluation stores phases as exponents,
so local multisets are compared exactly. These tests establish no
infinite-group statement or density theorem.
"""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import gcd, lcm, prod


def check(condition, *details):
    if not condition:
        raise AssertionError(details)


def powers(p, n):
    x = 1
    while x <= n:
        yield x
        x *= p


def b(n):
    return min([F(1, 2*a) for a in powers(2, n)] +
               [F(2, 3*a*c) for a in powers(2, n)
                for c in powers(3, n//a) if c > 1])


def h(p, k):
    r = max(powers(p, k))
    return F(p + 1 - k//r, p*r)


def cubic_example():
    f = {pow(3, k, 7): k % 3 for k in range(6)}
    g = {pow(2, k, 13): k % 3 for k in range(12)}
    check(len(f) == 6 and len(g) == 12)
    cells = {(i, j): 0 for i in range(3) for j in range(3)}
    bad = []
    for q in range(91):
        if gcd(q, 91) != 1:
            continue
        i, j = f[q % 7], g[q % 13]
        cells[i, j] += 1
        a = sorted([0, i, 2*i % 3])
        c = sorted((x + j) % 3 for x in a)
        check((a != c) == (i == 0 and j != 0), q)
        if a != c:
            bad.append(q)
    check(set(cells.values()) == {8} and len(bad) == 16)
    print("mod 91: 56 agreements in 72 reduced residue classes, 7/9 > 3/4")
    print("16 exceptions:", " ".join(map(str, bad)))


def evaluation(orders):
    L = lcm(*orders)
    points = list(product(*(range(d) for d in orders)))
    values = [[sum(a*b*(L//d) for a, b, d in zip(x, y, orders)) % L
               for x in points] for y in points]
    return points, values


def direct(orders, n):
    # For each local test store an integer label for each distinct spectrum.
    # Pairwise distance is the number of different labels, including zeros
    # and repetitions. Each point is retained, even the trivial character.
    points, rows = evaluation(orders)
    lists = list(combinations_with_replacement(range(len(points)), n))
    table = []
    for row in rows:
        labels = {}
        col = []
        for A in lists:
            key = tuple(sorted(row[x] for x in A))
            col.append(labels.setdefault(key, len(labels)))
        table.append(col)
    N = len(points)
    low, hits = N + 1, 0
    for i in range(len(lists)):
        for j in range(i):
            d = 0
            for col in table:
                d += col[i] != col[j]
                if d > low:
                    break
            if d < low:
                low, hits = d, 1
            elif d == low:
                hits += 1
    minimum = F(low, N)
    check(minimum >= b(n), orders, n)
    if orders == (3, 3) and n == 3:
        # Four possible subgroups of order three, three unordered pairs
        # of different cosets per subgroup.
        check(minimum == F(2, 9) and hits == 12)
    if orders == (2, 2, 2) and n == 4:
        check(minimum == F(1, 8))
    print("all lists", orders, "rank", n, "pairs", len(lists)*(len(lists)-1)//2,
          "min", minimum, "minimizers", hits)


def constructions():
    count = 0
    for a, j in product(range(6), range(4)):
        # Explicit signed product in the paper; for pure binary take a+1 signs.
        if j:
            dims = [3]*j + [3] + [2]*a
        else:
            dims = [2]*(a+1)
        if prod(dims) > 330:
            continue
        points, rows = evaluation(dims)
        signs = [0 if j and x[j] == 2 else (-1)**sum(x[j:]) for x in points]
        m = 2**a * 3**j
        check(sum(signs) == 0 and signs.count(1) == m)
        bad = 0
        for row in rows:
            left = sorted(v for s, v in zip(signs, row) if s == 1)
            right = sorted(v for s, v in zip(signs, row) if s == -1)
            bad += left != right
        expected = F(2, 3*m) if j else F(1, 2*m)
        check(F(bad, len(rows)) == expected, a, j)
        count += 1
        if a == 0 and j == 2:
            check(len(points) == 27 and bad == 2)
            print("Rank 9, elementary group of order 27: 2 discrepancies")
    print(count, "signed-product constructions checked by full local multisets")


def numerical_lemmas():
    for p in (2, 3, 5):
        for a, c in combinations_with_replacement(range(2, p), 2):
            before = F((p+1-a)*(p+1-c), p*p)
            after = h(p, a*c)
            check(after <= before, p, a, c)
    # Check the first rigidity table and all feasible b in the second one.
    target = {(3, 2): 2, (5, 2): F(12, 5), (5, 3): F(12, 5), (5, 4): 2}
    for (p, t), bound in target.items():
        for exp in range(1, 15):
            C = p**exp
            k = (4*C-1)//(3*t)
            check(C*h(p, k)*F(p+1-t, p) >= bound, p, C, t, k)
    tested = 0
    for p in (3, 5):
        for exponent in range(8):
            L = p**exponent
            for count in range(1, ((3+p)*L-1)//3 + 1):
                k = min(L, ((3+p)*L-1)//(3*count))
                q = max(1, L*h(p, k)-1)
                check(q*h(p, count) >= F(1, 2), p, L, count, k)
                tested += 1
    print("support compression, extension counts and", tested, "coset estimates passed")
    cap = 100000
    options = {a: F(1, 2*a) for a in powers(2, cap)}
    for a in powers(2, cap):
        for c in powers(3, cap//a):
            if c > 1:
                options[a*c] = F(2, 3*a*c)
    best = F(1)
    exceptions = []
    for m in range(1, cap+1):
        best = min(best, options.get(m, 1))
        if best > F(4, 5*m):
            exceptions.append(m)
        if m <= 128:
            check(best == b(m), m)
    check(exceptions == [15] and b(15) == F(1, 18))
    bounds = {k: h(3, k)*F(4, 5*(15//k)) for k in range(2, 16)}
    check([k for k in bounds if bounds[k] < b(15)] == [3])
    check(F(2, 3)*F(4, 25) >= b(15))
    print("4/(5m) comparison through", cap, "exception", exceptions)
    print("rank 15, B from 2 to 15:", " ".join(map(str, bounds.values())))
    print("B = 3 improved bound 8/75; target 1/18")


if __name__ == "__main__":
    cubic_example()
    for orders, n in [((2, 2), 2), ((3, 3), 3), ((9,), 3), ((2, 2, 2), 4),
                      ((2, 3), 5), ((3, 3), 4), ((2, 5), 4), ((3, 5), 3),
                      ((2, 3, 3), 3), ((5, 5), 2)]:
        direct(orders, n)
    constructions()
    numerical_lemmas()
    print("All finite checks passed.")

