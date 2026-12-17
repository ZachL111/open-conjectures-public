"""Exact finite illustrations for Infinite chains for the arithmetic derivative."""
from collections import defaultdict
from itertools import combinations, product
from math import gcd, isqrt


def prime(n):
    return n >= 2 and all(n % p for p in range(2, isqrt(n)+1))


def derivative(n):
    m, d, p = n, 0, 2
    while p*p <= m:
        while m % p == 0:
            m //= p
            d += n//p
        p += 1
    return d + (n//m if m > 1 else 0)


def ternary(p, q, r):
    return p*q + p*r + q*r


def table():
    rows = {3:(11,11,-1), 11:(11,7,7), 15:(5,5,-1), 23:(11,1,1),
            27:(11,11,11), 35:(11,7,-5), 39:(11,5,-7), 47:(1,1,-1)}
    assert set(rows) == {n for n in range(48) if n%12 in (3,11)}
    for n, a in rows.items():
        for shift in product((0,24), repeat=3):
            p,q,r = [x+y for x,y in zip(a,shift)]
            assert gcd(p*q*r,24) == 1 and p*q*r%12 == 11
            assert ternary(p,q,r)%48 == n
    print("Target classes and lifts checked:", len(rows), 8*len(rows))
    primes = [n for n in range(5,550) if prime(n)]
    edges, pairs = {}, 0
    for p,q in combinations(primes,2):
        if (p+q)%12 == 0:
            pairs += 1
            assert p*q%12 == 11 and derivative(p*q) == p+q
    for p,q,r in combinations(primes,3):
        n, m = ternary(p,q,r), p*q*r
        if m%12 == 11 and r*r < n < 9*p*p:
            assert n%12 in (3,11) and m not in edges
            assert n**3 < (27*m)**2 and m*m < n**3 and n < m
            assert derivative(m) == n
            edges[m] = n
    print("Binary edges checked:", pairs)
    print("Ternary edges checked:", len(edges))
    print("Distinct targets and prime targets:", len(set(edges.values())),
          sum(map(prime,set(edges.values()))))
    assert any(prime(n) for n in edges.values())


def prune():
    # Exercise the common-stage argument on all subsets of a depth-three tree.
    # Leaves need not branch in this finite model.
    kids = defaultdict(set)
    for m in range(2,16):
        kids[m//2].add(m)
    weight = {n:3**(n.bit_length()-1) for n in range(1,16)}
    mass = lambda S: sum(weight[n] for n in S)
    vertices = set(weight)
    depth = 0
    for mask in range(1 << 15):
        bad = {n for n in vertices if mask & (1 << (n-1))}
        budget = mass(bad)
        rounds = 0
        while True:
            nxt = bad | {n for n in vertices if mass(kids[n] & bad) >= 2*weight[n]}
            assert 2*mass(nxt) <= 2*budget + mass(bad)
            if nxt == bad:
                break
            rounds += 1
            bad = nxt
        assert mass(bad) <= 2*budget
        assert all(mass(kids[n]&bad) < 2*weight[n] for n in vertices-bad)
        depth = max(depth, rounds)
    print("Initial deletion sets checked:", 1 << 15)
    print("Maximum further rounds:", depth)
    assert depth == 3


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    table()
    prune()
