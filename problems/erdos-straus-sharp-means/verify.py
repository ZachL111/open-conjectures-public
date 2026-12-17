"""Exact finite checks for the prime means manuscript. Python 3.9+."""
from fractions import Fraction
from itertools import product
from math import gcd, isqrt


def primes(x):
    return [p for p in range(2, x+1) if all(p % d for d in range(2, isqrt(p)+1))]


def direct(m, p):
    for x in range(p//m+1, 3*p//m+1):
        a, b = m*x-p, p*x
        for y in range(max(x, b//a+1), 2*b//a+1):
            z, rem = divmod(b*y, a*y-b)
            if rem == 0:
                assert x <= y <= z
                yield x, y, z


def recover(p, m, triple):
    if m % p == 0 or all(i % p == 0 for i in triple):
        return 0
    is_one = sum(i % p == 0 for i in triple) == 1
    r, s, t = sorted(triple, key=lambda d: ((d % p == 0) != is_one, d))
    r, s, t = (r//p, s, t) if is_one else (r, s//p, t//p)
    d = gcd(r, s, t)
    r, s, t = r//d, s//d, t//d
    u, v, c = gcd(r,s), gcd(r,t), gcd(s,t)
    k = m*d
    assert u <= v and (r,s,t) == (u*v,u*c,v*c)
    e, rem = divmod(u+v,c)
    assert not rem
    if is_one:
        f = k*u*c-p
        assert e*f == k*u*u+1 and v*f == p*u+c
        assert p < k*u*c <= 4*p
        return 1
    assert k*u*v == p+e and p < k*u*v <= 8*p
    return 2


def counts(X):
    seen = [set() for _ in range(3)]
    num = set()
    fixed = [0, 0, 0]
    for p in primes(X):
        for m in range(1, 3*p+1):
            for triple in direct(m, p):
                i = recover(p,m,triple)
                num.add((p,m))
                x,y,z = triple
                if i in (1,2) and m > 1:
                    unit_triple = m*x, m*y, m*z
                    assert recover(p,1,unit_triple) == i
                    assert (p,1,unit_triple) in seen[i]
                seen[i].add((p,m,triple))
                fixed[i] += m == 4
    print("X", X, "pairs", len(num), "triples by [exceptional,I,II]",
          list(map(len, seen)), "m=4", fixed)


def divisors(n):
    return sorted({d for t in range(1, isqrt(n)+1) if n%t==0 for d in (t,n//t)})


def rho(k, g):
    return sum((k*u*u+1)%g == 0 for u in range(g))


def quadratic_points():
    checked = 0
    distances = 0
    for k, r in product(range(1,13), (1,2,3,5,6)):
        points = [(g,u,(k*u*u+1)//g) for u in range(-6,7)
                  for g in divisors(k*u*u+1)]
        for (g,u,h), (j,v,m) in product(points,repeat=2):
            d = g*m+j*h-2*k*u*v
            assert g*j*(d-2) == (g-j)**2 + k*(u*j-v*g)**2
            assert d >= 3 if (g,u,h) != (j,v,m) else d == 2
            distances += 1
        for g,u,h in points:
            for s,t in product((-2,-1,0,1,2),repeat=2):
                a,b,c,d = 1+k*s*t*r*r,s*r,t*r,1
                assert a*d-k*b*c == 1
                j = a*a*g-2*k*a*c*u+k*c*c*h
                v = (a*d+k*b*c)*u-a*b*g-c*d*h
                m = k*b*b*g-2*k*b*d*u+d*d*h
                assert j*m-k*v*v == 1 and j>0 and m>0
                assert all((x-y)%r==0 for x,y in zip((g,u,h),(j,v,m)))
                checked += 1
    print("Integral changes of basis", checked, "distance pairs", distances)


def local():
    congruences = 0
    densities = 0
    for k,c,r in product(range(1,10), (1,2,5), (1,3,5,7,15,21,35)):
        if gcd(r,2*k*c)>1:
            continue
        for g in range(1,40):
            vals = [(u,(k*u*u+1)//g) for u in range(r*g) if (k*u*u+1)%g==0]
            for side in (0,1):
                observed = sum((k*u*c-(h if side else g))%r ==0 for u,h in vals)
                expected = rho(k,g)
                for l in primes(r):
                    if r%l:
                        continue
                    if side:
                        expected *= (1 if g%l == 0 else
                                     sum((k*t*(c*g-t)-1)%l == 0 for t in range(l)))
                    else:
                        expected *= int(g%l!=0)
                assert observed == expected
                congruences += 1
    for l in primes(19)[1:]:
        for k,c in product(range(1,l),repeat=2):
            rows = [(e,f,u) for e,f,u in product(range(l),repeat=3)
                    if (e*f-k*u*u-1)%l==0]
            expected = Fraction(l-1, l*(l-1+rho(k,l)))
            assert expected == Fraction(sum((k*u*c-f)%l==0 for e,f,u in rows),len(rows))
            assert expected == Fraction(sum((k*u*c-e)%l==0 for e,f,u in rows),len(rows))
            count = sum((c*(e*f-1)-k*f)%l==0 for e,f in product(range(l),repeat=2))
            assert count == l-1
            densities += 1
    print("CRT lift counts", congruences, "local sieve density tests", densities)


def switch():
    n = 0
    for c in range(1,251):
        for r in divisors(c):
            qs = {q for q in divisors(c) if q%r == 0}
            assert {r*c//q for q in qs} == qs
            n += len(qs)
    print("Complementary level pairs", n)


if __name__ == "__main__":
    for cutoff in (13, 61, 151):
        counts(cutoff)
    quadratic_points()
    local()
    switch()
