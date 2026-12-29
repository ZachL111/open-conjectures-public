"""Direct check of the index-four character correction at composite levels.

Compare counts obtained by testing the two signs with the sum of four
products assembled separately at the individual prime powers.
"""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import product
from math import gcd, prod


def quadratic(p, v):
    return 1 if pow(v, (p - 1) // 2, p) == 1 else -1


def sign2(a, b, c, d):
    # An odd permutation on the three nonzero vectors fixes one vector.
    return -1 if sum(((a*x+b*y-x) % 2, (c*x+d*y-y) % 2) == (0,0)
                     for x,y in [(1,0), (0,1), (1,1)]) == 1 else 1


@lru_cache(None)
def matrix_table(q):
    table = defaultdict(Counter)
    for a,b,c,d in product(range(q), repeat=4):
        v = (a*d - b*c) % q
        if gcd(v,q) == 1:
            table[v][((a+d) % q, sign2(a,b,c,d) if q % 2 == 0 else 1)] += 1
    return table


def local(p,q,chars):
    out = [[0]*q for _ in range(4)]
    for v,bucket in matrix_table(q).items():
        weights = [quadratic(p,v) if p in chi else 1 for chi in chars]
        for (a,s),ca in bucket.items():
            for (b,t),cb in bucket.items():
                w1,w2 = s*weights[0],t*weights[1]
                for i,k in enumerate([1,w1,w2,w1*w2]):
                    out[i][(a+b)%q] += k*ca*cb
    return out


def verify(levels,chars):
    q = prod(levels.values())
    counts = [0]*q
    total = 0
    for v,bucket in matrix_table(q).items():
        s,t = (prod(quadratic(p,v) for p in chi) for chi in chars)
        total += sum(bucket.values())**2
        for (a,left),ca in bucket.items():
            for (b,right),cb in bucket.items():
                if (left,right) == (s,t):
                    counts[(a+b)%q] += ca*cb
    factors = [local(p,k,chars) for p,k in levels.items()]
    assert 4*sum(counts) == total
    for a,count in enumerate(counts):
        terms = [prod(f[i][a % len(f[i])] for f in factors) for i in range(4)]
        assert sum(terms) == 4*count, (q,chars,a,count,terms)
    print(f"q={q:2d} quadratic factors={chars}  index 4 and all {q} trace corrections pass")


if __name__ == "__main__":
    verify({2:2,3:3}, ((3,),(3,)))
    verify({2:2,3:9}, ((),(3,)))
    verify({2:2,3:3,5:5}, ((3,),(5,)))
    verify({2:2,3:3,5:5}, ((5,),(3,5)))
