"""Exact finite checks for descent, runnable in Python 3.9 or later."""
from bisect import bisect_right
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import permutations, product
from math import comb, gcd, prod


def divisors(copies):
    values = [1]
    for q, e in Counter(copies).items():
        values = [a*q**i for i in range(e+1) for a in values]
    assert len(values) == len(set(values))
    return sorted(values)


def sums(copies):
    values = divisors(copies)
    partial = [0]
    for b in values:
        partial.append(partial[-1]+b)
    return lambda x: partial[bisect_right(values,x)]


def saturation():
    limit = 30000
    ds = [[] for _ in range(limit+1)]
    for d in range(1,limit+1):
        for m in range(d,limit+1,d):
            ds[m].append(d)
    sigmas = [sum(a) for a in ds]
    counts = [0]*4
    for n in range(2,limit+1):
        if sigmas[n] <= 2*n:
            continue
        primes = [r for r in ds[n] if len(ds[r]) == 2]
        if any(sigmas[n//r] >= 2*(n//r) for r in primes):
            continue
        counts[0] += 1
        for b in ds[n][:-1]:
            R = [r for r in primes if (n//b) % r == 0]
            assert 1 <= 2*b-sigmas[b] < 2*b*sum(F(1,r) for r in R)
            counts[1] += 1
            counts[2] += gcd(b,n//b) > 1
        for r in primes:
            m = n
            while not m%r:
                m //= r
            assert sigmas[n]-2*n == r*(sigmas[n//r]-2*(n//r))+sigmas[m]
            assert sigmas[n]-2*n < 2*m
            counts[3] += 1
    print("Primitive abundant inputs, cuts, shared-prime cuts, deletions", *counts)


def stops():
    counts = [0]*4
    for exps in ((1,2,1,2,1), (1,1,2,1,1,2), (2,1,3,1,1,2)):
        factors = list(zip((2,3,5,7,11,13),exps))
        t = len(exps)
        copies = [p for p,e in factors for _ in range(e)]
        S = prod(copies)
        powers = [p**e for p,e in factors]
        for y in divisors(copies):
            if y < prod(sorted(powers)[-2:]) or y >= S:
                continue
            bad = {p for p,e in factors if S//(p**e)>y}
            observed = set()
            for perm in permutations(factors):
                r,e = perm[-1]
                if r not in bad:
                    continue
                b = 1
                for q in (p for p,a in perm for _ in range(a)):
                    if b*q > y:
                        break
                    b *= q
                j = sum(b%h == 0 for h in powers)
                assert 2 <= j <= t-2 and b <= y < b*max(p for p,a in factors)
                observed.add(b)
                counts[2] += 1
                counts[3] += e > 1
            assert t*len(observed) >= len(bad)*comb(t,2)
            counts[0] += 1
            counts[1] += bool(bad)
    assert counts[3]
    print("Stopping levels, positive levels, permutations, repeated final prime", *counts)


def probes():
    counts = [0]*6
    for wc,vc,sc in (
        ((2,2,3), (5,5,7), (11,11,13,13,17,19)),
        ((3,5), (7,7,11,13), (17,19,19,23,29,31)),
        ((2,2,2), (19,101,101), (103,103,107,109,109,109,113)),
        ((3,3,5), (), (7,11,13,13,17))
    ):
        w,V,S = map(prod,(wc,vc,sc))
        dv = divisors(vc)
        m = w*V
        fw,fm,fn = (sums(z) for z in (wc,wc+vc,wc+vc+sc))
        for y in sorted({F(r*S,h) for r in (1,2,5,17,37,191,701)
                         for h in divisors(sc) if r*max(sc)<=2*m*h}):
            groups = defaultdict(list)
            for pi,e in Counter(sc).items():
                if y*pi**e < S:
                    continue
                h = pi
                while y*h < S:
                    h *= pi
                x = y*h/S
                assert 1 <= x <= 2*m and S%h == 0
                b = dv[bisect_right(dv,x)-1]
                s = x/b
                assert b*fw(s) <= fm(x)
                if s > 2*w:
                    assert b < V
                    D = 1
                    for r in sorted(vc):
                        if r > s*D:
                            break
                        D *= r
                    else:
                        raise AssertionError("Missing gap")
                    counts[2] += 1
                groups[b].append((pi,h,s))
                counts[0] += 1
                counts[1] += pi != h
            for b,indices in groups.items():
                M = V//b
                for a in dv:
                    if M%a:
                        continue
                    seen = Counter()
                    total = 0
                    for pi,h,s in indices:
                        for q in set(vc+sc):
                            if (b*S)%q or q == pi:
                                continue
                            B,rem = divmod(S*b*a,h*q)
                            assert rem == 0 and (S*V)%B == 0
                            assert y/B == s*q/a
                            contribution = B*fw(s*q/a)
                            assert contribution == sum(B*z for z in divisors(wc) if B*z<=y)
                            total += contribution
                            seen[B] += 1
                            counts[3] += 1
                            counts[4] += gcd(b,M)>1
                    assert max(seen.values(),default=0)<=2 and total<=2*fn(y)
                    counts[5] += sum(j==2 for j in seen.values())
    assert all(counts)
    print("Omissions, repeated, gap cases, probes, shared-prime probes, collisions", *counts)


def forbidden():
    counts = [0]*4
    for exps in product(range(3),repeat=4):
        copies = [q for q,a in zip((3,5,23,149),exps) for _ in range(a)]
        ds = divisors(copies)
        H = 1
        bound = F(1)
        for r in copies:
            bound = max(bound,F(r,H))
            H *= r
            digits = [a for a in ds if H%a==0]
            assert all(b<=bound*a for a,b in zip(digits,digits[1:]))
            counts[0] += 1
        for B,T in ((2,20),(5,101),(17,103)):
            H = 1
            for r in copies:
                if 2*B*r>T*H:
                    break
                H *= r
            for q in (101,103,107,109,113,509,1511,104729,1000003):
                if any(B*a<=q<T*a for a in ds):
                    continue
                assert q>=T*H
                counts[1] += 1
                counts[2] += 1<H<prod(copies)
                counts[3] += H<prod(copies)
    assert all(counts)
    print("Prime additions, allowed ratios, partial products, stopped products", *counts)


if __name__ == "__main__":
    saturation()
    stops()
    probes()
    forbidden()
