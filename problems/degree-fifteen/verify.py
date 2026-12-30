#!/usr/bin/env python3
"""Exact integer sieve for characteristic polynomial disagreement in degree 15.
Python 3.10+. No packages, floating point arithmetic or network access.
"""
from collections import Counter
from functools import cache
from math import gcd, lcm, prod
from itertools import combinations

@cache
def factors(n):
    result = {}
    p = 2
    while p*p <= n:
        while n % p == 0:
            result[p] = result.get(p, 0) + 1
            n //= p
        p += 1 if p == 2 else 2
    if n > 1:
        result[n] = 1
    return result

def divisors(n):
    values = [1]
    for p, a in factors(n).items():
        values = [v*p**i for v in values for i in range(a+1)]
    return sorted(values)

def totient(n):
    return prod((p-1)*p**(a-1) for p,a in factors(n).items())

def possible_sections(N, s, defect):
    primes = factors(N)
    for p in primes:
        for P in ([(2,)] if p == 2 else [(p,), (2,p)]):
            b = prod(P)
            if N % b or gcd(defect, b) > 1:
                continue
            outside = prod(q**a for q,a in primes.items() if q not in P)
            step = lcm(p-1, outside)
            top = (450 if len(P) == 1 else 396)*p
            for u in range(step, s+1, step):
                if top*u < 2*N*(p-1):
                    continue
                if P == (2,) and (u == outside or (s-u) % 2):
                    continue
                yield b, u

def residual(N, w, b, defect):
    if not w:
        return True
    orders = []
    for e in divisors(N):
        if e % b or not (factors(e).keys() - factors(b).keys()):
            continue
        if gcd(e, defect) != 1:
            continue
        if lcm(totient(e), defect) <= w:
            orders.append(e)
    if not orders or w % gcd(*(lcm(totient(e), defect) for e in orders)):
        return False
    for p, a in factors(N).items():
        if b % p and w % (p**a) and all(e % p for e in orders):
            return False
    return True

def check():
    # If r >= 233, both projection ranks are at least 8.
    # The two averaging comparisons at k = 50, with denominators cleared.
    assert 450*(225**50-217**50) > 370*225**50
    assert 225*(2*225**50-220**50-175**50) > 370*225**50
    counts = Counter()
    rows = []
    for j in range(1,16):
        for s in range(1, 4*(450-30*j+2)):
            counts['box'] += 1
            if j >= 6 and s >= 928:
                continue
            N = 225*s+15*j
            primes = factors(N)
            defect = prod(p for p in (3,5) if primes[p] == 1)
            if s % defect:
                continue
            if s % 2 and s < N // 2**primes.get(2,0):
                continue
            counts['initial'] += 1
            candidates = list(possible_sections(N, s, defect))
            if candidates:
                counts['nonempty'] += 1
            counts['sections'] += len(candidates)
            # Check before using uniqueness of the minimal set.
            for (a,_),(b,_) in combinations(candidates,2):
                assert not (a % b and b % a), (N, s, a, b)
            for b,u in candidates:
                if residual(N, s-u, b, defect):
                    rows.append((s,j,N,b,u,s-u))
    print('Pairs in rank box:', counts['box'])
    print('After rank, defect and parity:', counts['initial'])
    print('Pairs admitting a section:', counts['nonempty'])
    print('Section candidates before residual test:', counts['sections'])
    print('All candidate prime sets in each pair are nested.')
    print('s   j     N   rad(P)   u   s-u')
    for row in sorted(rows):
        print('%3d %2d %6d %5d %5d %4d' % row)
    assert sorted(rows) == [
        (10,12,2430,3,10,0), (10,12,2430,6,10,0),
        (230,6,51840,6,230,0), (340,3,76545,3,280,60),
        (680,6,153090,3,490,190), (680,6,153090,3,560,120),
        (680,6,153090,6,560,120)]
    print('Integer checks passed. The residual rows require the written proofs.')

if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O to retain the assertions.')
    check()
