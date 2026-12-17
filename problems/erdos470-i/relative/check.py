"""Finite arithmetic checks for the relative sparsity paper, Python 3.9+."""
from bisect import bisect_right
from fractions import Fraction as F
from itertools import permutations
from math import comb, gcd, isqrt, prod


def divisors(factors):
    assert len({p for p,a in factors}) == len(factors)
    result = [1]
    for p, a in factors:
        result = [d*p**i for i in range(a+1) for d in result]
    assert len(set(result)) == len(result) == prod(a+1 for p,a in factors)
    return sorted(result)


def initial_checks(limit):
    D = [[] for _ in range(limit+1)]
    for t in range(1, limit+1):
        for m in range(t, limit+1, t):
            D[m].append(t)
    S = list(map(sum, D))
    seen = {}
    counts = [0]*4
    for n in range(1, limit+1):
        primes = [p for p in D[n] if len(D[p]) == 2]
        if prod(primes) == n:
            key = F(S[n], n)
            assert key.numerator*n == key.denominator*S[n]
            assert key not in seen
            seen[key] = n
        if S[n] <= 2*n or any(S[n//p] >= 2*(n//p) for p in primes):
            continue
        counts[0] += 1
        d, m, K = len(primes), 1, F(2)
        assert (S[n]-2*n)*max(primes) < 2*n
        for p in primes:
            assert p < 2*d*m
            K = max(K, F(p, S[m]))
            while n % (m*p) == 0:
                m *= p
            total = 0
            for b in D[m]:
                if total:
                    assert total*K >= b
                total += b
                counts[1] += 1
            assert total*K >= 2*m
        f = prod(p for p in primes if n % (p*p))
        U = n//f
        assert U*f == n and gcd(U, f) == 1
        M = 1
        for p in [p for p in primes if f % p == 0] + [1]:
            t = f//M
            s = D[t]
            assert all(b <= a*2*d*U*M for a, b in zip(s, s[1:]))
            counts[2] += 1
            Q = max(primes)
            i = bisect_right([a*a for a in s], Q)-1
            if i+1 < len(s):
                u, v = s[i], s[i+1]
                assert u*u <= Q < v*v and v <= u*2*d*U*M
                # Product of the two spacing gains, including U.
                lo, hi = min(F(u*M), F(Q,u*M)), F(Q,v)
                if (u*M)**2 <= Q:
                    assert U*lo*hi*2*d >= Q
                if (u*M)**2 >= Q:
                    # Filling from small prime factors reaches within one factor.
                    a = u
                    for r in primes:
                        if M % r == 0 and a*a < Q:
                            a *= r
                    assert a*a >= Q
                counts[3] += 1
            M *= p
    print("Squarefree indices, primitive abundant inputs, prefix digits, splits, crossings",
          len(seen), *counts)


def permutation_checks():
    totals = [0]*3
    for exps in ((1,1,1,1,1), (1,2,1,2,1), (1,1,2,1,1,1), (2,1,3,1,1,2)):
        factors = list(zip((2,3,5,7,11,13), exps))
        t = len(factors)
        powers = [p**a for p, a in factors]
        V = prod(powers)
        for y in divisors(factors):
            if y < prod(sorted(powers)[-2:]) or y >= V:
                continue
            l = sum(a == 1 and V//p > y for p, a in factors)
            stops = set()
            for order in permutations(factors):
                p, a = order[-1]
                if a != 1 or V//p <= y:
                    continue
                b = 1
                for r, e in order:
                    for _ in range(e):
                        if b*r > y:
                            break
                        b *= r
                    if b*r > y and b % (r**e):
                        break
                j = sum(b % power == 0 for power in powers)
                assert 2 <= j <= t-2 and b <= y < max(powers)*b
                stops.add(b)
                totals[2] += 1
            assert t*len(stops) >= l*comb(t,2)
            totals[0] += 1
            totals[1] += l > 0
    print("Stopping levels, positive levels, permutations on the event", *totals)


def local_checks():
    # A finite divisibility example for the local and scaled intervals.
    factors = [(p,1) for p in (3,5,97,101,103,107,109,113,127,131,137,139)]
    P = max(p for p,a in factors)
    dz = divisors(factors)
    z = dz[-1]
    lo, hi = P*P, F(2*z,P)
    total = tested = 0
    for b in dz:
        if lo < b <= hi:
            assert total*10000 >= b*10001
            tested += 1
        if b <= hi:
            total += b
    assert total*10000 >= hi*10001
    # The scaling factor shares 3 with z, so its exponent in m is two.
    dm = divisors([(3,2)] + factors[1:] + [(149,1),(151,1)])
    assert len(set(dm)) == len(dm) == 3*2**13 and dm[-1] == z*3*149*151
    assert all(dm[-1] % b == 0 for b in dm)
    sums = [0]
    for b in dm:
        sums.append(sums[-1]+b)
    set_m = set(dm)
    scaled = 0
    for a in divisors([(3,1),(149,1),(151,1)]):
        assert all(b*a in set_m for b in dz)
        for x in (lo*a, hi*a):
            assert sums[bisect_right(dm,x)]*10000 >= 10001*x
            scaled += 1
    print("Local left limits, scaled endpoints", tested, scaled)


def primes_up_to(n):
    sieve = bytearray([1])*(n+1)
    for p in range(2, isqrt(n)+1):
        if sieve[p]:
            sieve[p*p::p] = bytes((n-p*p)//p+1)
    return [p for p in range(2, n+1) if sieve[p]]


def next_prime(t, primes):
    n = int(t)+1
    assert n > 2
    while True:
        for p in primes:
            if p*p > n:
                return n
            if n % p == 0:
                break
        else:
            raise AssertionError("sieve too short")
        n += 1


def ratio(a):
    S = prod(p+1 for p in a)
    assert 2*prod(a) > S
    return F(S, 2*prod(a)-S)


def construction_checks():
    P = 1200
    scales = [P]
    for i in range(5):
        P = isqrt(isqrt(P**5))
        scales.append(P)
    # The rational bounds follow by summing the exponential series to 1/6!
    # and using a geometric bound with ratio 1/7 for the rest.
    low, high = F(271,100), F(272,100)
    primes = primes_up_to(isqrt(int(16*5*P*high**5))+100)
    a = [3,5,7,11]
    for V in scales:
        r = ratio(a)
        p = next_prime(r + r*(r+1)/(2*V-r), primes)
        assert r < p < r+r*(r+1)/(V-r) and p < V
        a.append(p)
        assert ratio(a) == r*(p+1)/(p-r)
        assert V <= ratio(a) <= 2*V
    print("Integer scales for the deficient prefix", *scales)
    for k in (3,4,5):
        q = []
        for j in range(k-2):
            u = next_prime(8*k*P*high**j, primes)
            assert 8*k*P*high**j < u < 8*k*P*low**(j+1)
            q.append(u)
        r = ratio(a+q)
        p = next_prime(r, primes)
        s = next_prime(8*k*P*high**k, primes)
        assert P <= r <= 12*P and r < p < r+P/(100*k*high**k)
        assert max(a) < p < min(q) <= max(q) < s < 16*k*P*low**k
        h = a+[p]+q+[s]
        assert len(set(h)) == len(h)
        assert ratio(h[:-1]) > s
        S = prod(t+1 for t in h)
        n = prod(h)
        assert S > 2*n and all(S//(t+1) < 2*(n//t) for t in h)
        print("Primitive abundant example with", k, "new primes", n)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    initial_checks(24000)
    permutation_checks()
    local_checks()
    construction_checks()
