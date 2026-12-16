"""Reduced denominator of the cyclic q-Narayana expression in Guo-Wang 6.4.

The classification uses only the input residues. For comparison check.direct
builds the defining sum over integers, without cyclotomic simplifications.
"""
from math import gcd
from itertools import product
from functools import lru_cache
from check import direct, quotient, mul, bracket, one

if not __debug__:
    raise RuntimeError('Enable assertions')


def poles(nodes):
    m = len(nodes)
    orders = []
    if m % 2 == 0:
        g = gcd(*(n + 2 * (i % 2) for i, n in enumerate(nodes)))
        orders.extend(d for d in range(4, g + 1) if g % d == 0)
    a = tuple(n % 3 for n in nodes)
    if a[0] == 0 and max(a) <= 1 and all(a[i - 1] + a[i] for i in range(m)):
        orders.insert(0, 3)
    return tuple(orders)


@lru_cache(None)
def phi(d):
    assert d >= 2
    return quotient(bracket(d), mul(*(phi(b) for b in range(2, d) if d % b == 0)))


def divisible(a, b):
    assert b[-1] == 1
    c = list(a)
    for i in reversed(range(len(c) - len(b) + 1)):
        t = c[i + len(b) - 1]
        if t:
            for j, u in enumerate(b):
                c[i + j] -= t * u
    return not any(c)


def case(n, r, j):
    _, a, b = direct(n, r, j, True)
    D = poles(n)
    c = quotient(mul(a, *(phi(d) for d in D)), b)
    for d in D:
        assert not divisible(c, phi(d)), (n, r, j, D, d)
    return c, D


def tests():
    for m, b in ((1, 10), (2, 12), (3, 7), (4, 5), (5, 3)):
        for n in product(range(1, b + 1), repeat=m):
            for r, j in ((0, 0), (1, m), (2, 2*m), (3, -2), (0, 2*m+1)):
                yield n, r, j
    for n in ((3, 1, 1), (3, 1, 1, 3, 1), (4, 2), (6, 4), (8, 6),
              (9, 7), (12, 10), (15, 13), (6, 7, 6, 4, 1), (4, 6, 8, 2)):
        for j in range(-3, 2*len(n)+4):
            yield n, (j + 3) % 5, j


if __name__ == '__main__':
    total = failures = negative = regular_negative = 0
    examples = {}
    for n, r, j in tests():
        c, D = case(n, r, j)
        total += 1
        failures += int(bool(D))
        if D:
            examples.setdefault(D, n)
        if 0 <= j <= 2*len(n) and min(c) < 0:
            negative += 1
            if not D:
                regular_negative += 1
                if regular_negative <= 3:
                    print('negative integral',n,r,j,min(c),flush=True)
            if negative <= 3:
                print('negative cleared',n,r,j,min(c),flush=True)
    print('Reduced denominator matched', total, 'cases including', failures, 'with poles')
    print('Examples by tuple of pole orders', sorted(examples.items()))
    print('Negative coefficient after clearing', negative, 'of which integral', regular_negative)
