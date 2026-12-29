"""Exact finite checks for the sum of two traces with equal unit determinant.

Run with Python 3.9+ and no external dependencies. The enumeration uses
matrix entries directly, independently of the proposed local parametrization.
"""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product


def check(condition, detail):
    if not condition:
        raise AssertionError(detail)


def critical(p, e, a, t):
    """Average the infinite critical density on t mod p^a, where a >= 2e."""
    k = a - 2 * e
    initial = sum(Q(1, p ** (2 * h)) for h in range(k)
                  if t % p ** (2 * e + h) == 0)
    # Deeper indicators have relative measure p^(k-h) on the zero class.
    tail = Q(1, p ** (2 * k)) if t == 0 else 0
    return p ** (2 * e) * ((1 - Q(1, p**3)) * initial + tail)


def full(p, a, t):
    """Finite average of the positive expansion for the full group."""
    b = Q(p*p - p - 1, (p - 1) * (p*p - 1)**2)
    c = Q(1, p*p * (p*p - 1)**2)
    if a == 1:
        return 1 - b + p * b * (t == 0)
    return 1 - b + p * (b - c) * (t % p == 0) + c * critical(p, 1, a, t)


def enumerate_matrices(p, q, m):
    """Bucket each invertible matrix modulo q by its class mod m and determinant."""
    table = defaultdict(lambda: defaultdict(Counter))
    for x, y, z, w in product(range(q), repeat=4):
        d = (x*w - y*z) % q
        if d % p:
            key = (x % m, y % m, z % m, w % m)
            table[key][d][(x + w) % q] += 1
    return table


def pair_counts(q, left, right):
    """Count ordered pairs by trace sum via convolution at each determinant."""
    out = [0] * q
    for d, row in left.items():
        for x, nx in row.items():
            for y, ny in right[d].items():
                out[(x + y) % q] += nx * ny
    return out


def coset_type(p, e, q, A, B):
    """Find j and lift B to determinant det(A) using one unit cofactor."""
    x, y, z, w = A
    u, v, r, s = B
    j = 0
    while j < e and all(t % p**(j+1) == 0 for t in
                        (x-w, y, z, x+u, y+v, z+r, w+s)):
        j += 1
    delta = x*w - y*z - u*s + v*r
    if u % p:
        s += delta * pow(u, -1, q)
    else:
        r -= delta * pow(v, -1, q)
    check((x*w - y*z - u*s + v*r) % q == 0, (A, B, q))
    return j, (x + w + u + s) % p**(e+j)


def run(p, a, e=0):
    """When e > 0, check every coset mod p^e and every target mod p^a."""
    q, m = p**a, p**e
    check(0 <= 2*e <= a, (p, a, e))
    table = enumerate_matrices(p, q, m)
    groups = defaultdict(list)
    for A in table:
        x, y, z, w = A
        groups[(x*w - y*z) % m].append(A)
    totals = [0] * q
    kinds = Counter()
    expected = {}
    for block in groups.values():
        for A, B in product(block, repeat=2):
            counts = pair_counts(q, table[A], table[B])
            totals = [x+y for x, y in zip(totals, counts)]
            if not e:
                continue
            j, s = coset_type(p, e, q, A, B)
            kinds[j] += 1
            if (j, s) not in expected:
                step = p**(e+j)
                density = ([critical(p, e, a, t) for t in range(q)]
                           if j == e else [step * (t % step == s) for t in range(q)])
                # Each coset has p^(7(a-e)) lifts with equal determinant.
                expected[j, s] = [Q(p**(7*(a-e)), q) * y for y in density]
            check(counts == expected[j, s], (p, a, e, A, B, j, s, counts))
    if e:
        check(set(kinds) == set(range(e+1)), kinds)
        check(kinds[e] == m - m//p, kinds)
    size = (q - q//p) * (p**(3*a-2) * (p*p-1))**2
    check(sum(totals) == size, (p, a, sum(totals), size))
    for t, count in enumerate(totals):
        check(Q(q * count, size) == full(p, a, t), (p, a, t, count))
    msg = f"q={q:2d}  all {q} target classes pass"
    if e:
        msg += f"  cosets mod {m} by j = {dict(sorted(kinds.items()))}"
    print(msg)
    if q in (9, 27):
        value = Q(q * totals[3], size)
        check(totals[3] == {9: 300348, 27: 218953692}[q], totals)
        check(value == Q(103, 96), value)
        print(f"      T=3  {totals[3]} pairs out of {size}, normalized = {value}")
    if q == 27:
        value = Q(q * totals[9], size)
        check(totals[9] == 222024240 and value == Q(235, 216), totals)
        print(f"      T=9  {totals[9]} pairs out of {size}, normalized = {value}")


if __name__ == "__main__":
    for prime in (2, 3, 5, 7, 11, 13):
        run(prime, 1)
    for case in ((2, 2, 1), (2, 3, 1), (2, 4, 2), (2, 5, 2),
                 (3, 2, 1), (3, 3, 1), (5, 2, 0)):
        run(*case)
    print("All exact finite checks passed.")
