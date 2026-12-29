"""Exact finite tests for the angular and squarefree models in fixed.tex.

Uses rational arithmetic for the coefficients of Laurent polynomials and for
integrals of the triangle function. No test asserts a result about primes.
"""
from collections import defaultdict
from fractions import Fraction as F
from math import gcd


def times(a, b):
    out = defaultdict(F)
    for i, x in a.items():
        for j, y in b.items():
            out[i+j] += x*y
    return {i:x for i,x in out.items() if x}


def cosine(m):
    return {0:F(1)} if not m else {-m:F(1,2),m:F(1,2)}


def weighted(m):
    w = {0:1,-2:F(-1,2),2:F(-1,2)}
    u = {j:1 for j in range(-m, m+1, 2)}
    h = times(w,u)
    assert h == {**cosine(m), **{k:-v for k,v in cosine(m+2).items()}}
    return h


def test_line():
    data = [weighted(i) for i in range(60)]
    for m, A in enumerate(data):
        for n, B in enumerate(data):
            cross = {j:x*B[-j] for j,x in A.items() if -j in B}
            assert cross.get(0,0) == (m == n == 0)
            for M in (4,5,8,16,32):
                high = sum(v for j,v in cross.items() if abs(j)>M)
                if min(m,n)<M-1 or abs(m-n)>2:
                    assert high == 0
                assert abs(high) <= 1
                if m == n == 0:
                    assert sum(cross.values()) == F(3,2)
    print("Angular identities pass for 3600 pairs and 5 cutoffs.")


def cap(x):
    return max(F(0), 1-abs(x))


def integrated(b, q, j, R):
    # Integrate max(0, 1-|Rb/q-jc|) by splitting at all corners.
    u = F(R*b, q)
    pts = {F(1), F(2)}
    if j:
        for s in (-1,0,1):
            c = (u-s)/j
            if 1<c<2:
                pts.add(c)
    z = sorted(pts)
    return sum((b-a)*(cap(u-j*a)+cap(u-j*b))/2 for a,b in zip(z,z[1:]))


def test_filter():
    count = 0
    for q in (1,3,5,7,15,21,35):
        phi = sum(gcd(k,q)==1 for k in range(q))
        for R in (8,11,16,41,64):
            for j in range(28):
                B = q*(2*j+1)//R+2
                mass = sum((integrated(b,q,j,R) for b in range(-B,B+1)
                            if gcd(b,q)==1),F(0))/phi
                if q==1 and j==0:
                    assert mass == 1
                else:
                    if q*(2*j+1)<=R:
                        assert mass == 0
                    assert 0 <= mass <= F(6*q,R*phi)
                count += 1
    print(f"Triangle integrals and frequency exclusions pass for {count} triples.")


def test_local():
    for p in (3,5,7,11,13):
        squares = {u*u%p for u in range(1,p)}
        for d in range(1,p):
            h = [0]*p
            for a in range(p):
                for e in range(p):
                    h[(a+e)%p] += 2*p-1 if (a*e-d)%p==0 else p-1
            q = [F(v,p*(p*p-1)) for v in h]
            assert sum(q)==1
            chi = 1 if d in squares else -1
            s = sum(v*v for v in q)
            assert s==F(p**3-p-1-chi,(p*p-1)**2)
            assert s>=F(1,p)
    print("Local trace collision identities pass at 3, 5, 7, 11 and 13.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O.")
    test_line()
    test_filter()
    test_local()
