"""Finite tests for the all-numerator enumeration. Requires Python 3.9+."""
from itertools import product
from math import gcd, isqrt, prod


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


def batch(bs, primes_in):
    # Exact reference tree. Small tests use scalar reductions at each node.
    if not bs:
        return
    z = prod(bs)
    selected = [p for p in primes_in if z % p == 0]
    if len(bs) > 1:
        h = len(bs)//2
        yield from batch(bs[:h], selected)
        yield from batch(bs[h:], selected)
        return
    divisors = [1]
    for p in selected:
        old, power = divisors.copy(), 1
        while z % p == 0:
            z //= p
            power *= p
            divisors.extend(d*power for d in old)
    if z != 1:
        divisors += [z*d for d in divisors]
    yield divisors


def rows(X):
    for m in range(1, 3*X+1):
        for u in range(1, 8*X//m+1):
            for d in range(1, 8*X//(m*u)+1):
                yield m, u, d, m*u*d


def solve(X):
    pp = set(primes(X))
    records = set()

    def add(m, p, triple):
        x, y, z = sorted(triple)
        assert x > 0 and m*x*y*z == p*(x*y+x*z+y*z)
        records.add((p,m,x,y,z))

    for p in pp:
        for m in (1,2,3):
            for xyz in direct(m,1):
                add(m*p,p,xyz)
                add(m,p,[p*t for t in xyz])

    rr = list(rows(X))
    bs = [q*u+1 for _,u,_,q in rr]
    divisors = list(batch(bs,primes(9*X)))
    assert len(divisors) == len(rr)
    for (m,u,d,q),B,ff in zip(rr,bs,divisors):
        small = {j for j in range(1,isqrt(B)+1) if B % j == 0}
        assert set(ff) == small | {B//j for j in small}
        for f in ff:
            for p in range((-f-1)%q+1,X+1,q):
                if p not in pp or m % p == 0:
                    continue
                c = (p+f)//q
                v, r = divmod(p*u+c,f)
                if r == 0 and (u*v*c*d)%p:
                    add(m,p,(p*u*v*d,u*c*d,v*c*d))

    div = [[] for _ in range(16*X+1)]
    for k in range(1,16*X+1):
        for j in range(k,len(div),k):
            div[j].append(k)
    for m,u,v,q in rr:
        if v < u:
            continue
        for e in div[u+v]:
            if gcd(e,q) > 1:
                continue
            for p in range((-e-1)%q+1,X+1,q):
                if p not in pp or m % p == 0:
                    continue
                c, d = (u+v)//e, (p+e)//q
                if u*v*d % p:
                    add(m,p,(u*v*d,p*u*c*d,p*v*c*d))
    return records, len(rr)


def jacobi(a, n):
    if n % 2 == 0:
        return 0
    out = 1
    for p in primes(n):
        while n % p == 0:
            n //= p
            sign = pow(a,(p-1)//2,p)
            out *= -1 if sign == p-1 else sign
    return out


def check():
    for X in (5, 13, 31, 67, 101):
        got, count = solve(X)
        expected = {(p,m,*xyz) for p in primes(X) for m in range(1,3*p+1)
                    for xyz in direct(m,p)}
        assert expected == got
        print("X", X, "rows", count, "numerator-prime pairs",
              len({t[:2] for t in got}), "triples", len(got))
    tested = 0
    for A,s in product(range(1,51),range(1,121)):
        roots = sum((A*x*x+1)%s == 0 for x in range(s))
        rhs = 4*sum(jacobi(-A,r) for r in range(1,s+1) if s%r == 0)
        assert roots <= rhs
        tested += 1
    print("Quadratic root bounds:", tested)


if __name__ == "__main__":
    check()
