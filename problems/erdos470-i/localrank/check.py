"""Small controls for the rank and height arguments. Standard library."""
from functools import lru_cache
from math import prod, gcd, isqrt
from fractions import Fraction


@lru_cache(None)
def valuations(n):
    assert n > 0
    fac = {}
    q = 2
    while q*q <= n:
        while n % q == 0:
            fac[q] = fac.get(q, 0) + 1
            n //= q
        q = 3 if q == 2 else q+2
    if n > 1:
        fac[n] = 1
    return fac


def rank(rows, ell):
    basis = {}
    for row in rows:
        a = {j: Fraction(c) if ell == 0 else c % ell
             for j, c in row.items()}
        while any(a.values()):
            j = min(j for j in a if a[j])
            if j not in basis:
                if ell:
                    basis[j] = {k: v*pow(a[j], -1, ell) % ell
                                for k, v in a.items()}
                else:
                    basis[j] = {k: v/a[j] for k, v in a.items()}
                assert basis[j][j] == 1
                break
            scale = a[j]
            for k, v in basis[j].items():
                a[k] = a.get(k, 0)-scale*v
                if ell:
                    a[k] %= ell
            assert a[j] == 0
    return len(basis)


def local():
    limit = 18000
    sigma = [0]*(limit+1)
    for v in range(1, limit+1):
        for t in range(v, limit+1, v):
            sigma[t] += v
    checked = drops = abundant = 0
    for n in range(2, limit+1):
        pieces = [(p**(a+1)-1)//(p-1) for p, a in valuations(n).items()]
        assert prod(pieces) == sigma[n]
        rows = [valuations(z) for z in pieces]
        r = rank(rows, 0)
        assert 1 <= r <= len(valuations(sigma[n]))
        assert r <= len(pieces)
        for ell in (2, 3, 5, 7):
            rl = rank(rows, ell)
            assert 0 <= rl <= r
            drops += (rl < r)
            checked += 1
        abundant += sigma[n] > 2*n
    assert rank([{2: 1, 5: 2}, {2: 1, 7: 2}], 2) == 1
    assert rank([{2: 1, 5: 2}, {2: 1, 7: 2}], 0) == 2
    print("Rank comparisons, strict drops, abundant integers", checked, drops, abundant)


def geometric():
    counts = [0, 0, 0]
    for u in range(2, 18):
        for v in range(1, u):
            if gcd(u, v) != 1:
                continue
            for m in range(2, 10):
                G = (u**m-v**m)//(u-v)
                assert G == sum(u**(m-1-i)*v**i for i in range(m))
                w = set(valuations(u*v*(u**m-v**m)))
                for ell in (2, 3, 5, 7):
                    minimum = ((4,3,3) if v == 1 else (6,5,4))[min(ell-2,2)]
                    if m < minimum:
                        continue
                    B = {q for q, a in valuations(G).items() if a % ell}
                    assert B <= w
                    assert prod(w-B)**ell <= (u*v*(u-v))**ell * G
                    assert prod(w-B)**12 <= u**(11*m)
                    j = 1 if v == 1 else 2
                    assert 12*(m+ell*(j+1)-1) <= 11*m*ell
                    counts[min(ell-2,2)] += 1
    assert all(counts)
    print("Geometric support weights for ell=2, ell=3, ell>=5", *counts)


def gaps():
    last = {}
    checked = count = 0
    for p in range(1, 12001):
        n = p*p+p+1
        d = prod(q for q, a in valuations(n).items() if a % 2)
        z = isqrt(n//d)
        assert d*z*z == n
        if d in last:
            r, w = last[d]
            assert (2*p+1)*w-(2*r+1)*z >= 1
            assert 3*z > 4*w and 3*p > 4*r
            count += 1
        last[d] = (p, z)
        checked += 1
    assert count > 0
    print("Quadratic values and repeated squareclasses", checked, count)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit("Enable Python assertions")
    local()
    geometric()
    gaps()
