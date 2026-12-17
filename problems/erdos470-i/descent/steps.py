"""Exact tests for the exchanges and many-prime criterion. Python 3.9+."""
from fractions import Fraction
from itertools import combinations
from math import isqrt, prod


def divisors(copies):
    ds = {1}
    for q in copies:
        ds.update({a*q for a in ds})
    return sorted(ds)


def prime(n):
    return n > 1 and all(n % i for i in range(2, isqrt(n) + 1))


def factors(n):
    copies = []
    d = 2
    while d * d <= n:
        while n % d == 0:
            copies.append(d)
            n //= d
        d += 1
    return copies + ([n] if n > 1 else [])


def witness(copies, b, bound):
    missing = max(factors(prod(copies)//b))
    prefix = 1
    for r in copies:
        if r > missing:
            break
        if r >= bound*prefix:
            return r, missing
        prefix *= r
    raise AssertionError("missed gap")


def ratios():
    total = high = repeated = 0
    for v in range(2, 10001):
        copies = factors(v)
        ds = divisors(copies)
        for b, c in zip(ds, ds[1:]):
            total += 1
            bound = Fraction(c, b)
            r, missing = witness(copies, b, bound)
            assert v % (b*missing) == 0 and r <= missing
            assert r >= bound * prod(q for q in copies if q < r)
            high += bound > 10
            repeated += len(set(copies)) < len(copies)
    assert min(total, high, repeated) > 0
    print("Successive ratios, ratios above ten, ratios on nonsquarefree inputs",
          total, high, repeated)


def exchanges():
    # Real divisor layers. An interval is supplied abstractly. Test the
    # effect of using one element from each pair by exact bitsets.
    rlist = [p for p in range(1009, 1210) if prime(p)]
    nprimes = len(rlist)
    count = extensions = 0
    for v in (15, 45, 105, 315, 1155):
        for z in (1, 13, 17):
            for s in (509, 677, 991, 1000):
                for step in (3, 5, 7, 9):
                    x = z*s
                    assert x < rlist[0]*z
                    pairs = list(zip(rlist[:step], rlist[step:2*step]))
                    assert len(pairs) == step
                    D = max(b-a for a, b in pairs)
                    f = max(t for t in divisors(factors(v)) if t*D <= s)
                    pairs = [(a*z*f, b*z*f) for a, b in pairs]
                    n = v*z*prod(rlist)
                    assert all(n % w == 0 and w > x for pair in pairs for w in pair)
                    assert len({w for pair in pairs for w in pair}) == 2*step
                    mask = (1 << (x+1))-1
                    low, high = 0, x
                    for a, b in pairs:
                        assert 0 < b-a <= x
                        mask = (mask << a) | (mask << b)
                        low += a
                        high += b
                        assert mask == (1 << (high+1)) - (1 << low)
                        extensions += 1
                    assert high-low > x
                    assert high+low == x+sum(a+b for a,b in pairs)
                    count += 1
    print("Exchange primes, configurations, individual intervals",
          nprimes, count, extensions)


def certificate(S, D, A, p, qs):
    assert all(prime(q) for q in qs) and len(set(qs)) == len(qs)
    Q = prod(qs)
    linear = sum(Q//q for q in qs)
    total = prod(q+1 for q in qs)
    assert total == sum(divisors(qs))
    E = S*total - (S+D)*Q
    lower = S*(total-Q-linear) + A*linear
    return lower < E < min(Q, p*(Q//max(qs)))


def even_examples():
    qs = [q for q in range(3, 400) if prime(q)]
    checked = hits = 0
    for a in range(1, 7):
        u = 2**a
        S = 2*u-1
        for p, q in combinations(qs, 2):
            checked += 1
            if not certificate(S, 1, 0, 1, (p, q)):
                continue
            n = u*p*q
            copies = [2]*a+[p,q]
            ds = divisors(copies)
            E = sum(ds)-2*n
            assert 0 < E < p and E > S
            assert sum(d for d in ds if d <= E) < E
            for r in set(copies):
                assert sum(d for d in ds if (n//r) % d == 0) < 2*(n//r)
            hits += 1
    assert hits
    print("Two-prime tests at powers of two, primitive weird successes", checked, hits)

def synthetic():
    # S,D,A,p here are formal parameters, not a claim about a real base.
    S, D, A, p = 10**8, 2, 12, 60000
    cases = 0
    for t in (4, 5, 7, 9, 12):
        P = Fraction(t*S,D)
        assert t*(D+A)*100 <= p
        qs = []
        R = Fraction(0)
        for i in range(t-3):
            a = 1002 if R >= 0 else 996
            lo = int(P*a/1000)
            q = next(q for q in range(lo,lo+10000) if q not in qs and prime(q))
            assert q*1000 <= P*(a+2)
            qs.append(q)
            R += P/q-1
            assert abs(R) < Fraction(5,1000)
        Y = 3*P/(3-R+Fraction(p,4*S))
        for _ in range(3):
            q = next(q for q in range(int(Y), int(Y)+5000) if q not in qs and prime(q))
            assert abs(q/Y-1) < Fraction(1,100)
            qs.append(q)
        assert abs(sum(Y/q for q in qs[-3:])-3) < Fraction(p,100*S)
        assert all(abs(q/P-1)<Fraction(1,20) for q in qs)
        assert Fraction(p,5*S) < sum(P/q for q in qs)-t < Fraction(3*p,10*S)
        assert certificate(S,D,A,p,qs)
        cases += 1
    print("Formal-parameter examples with at least four new primes", cases)


if __name__ == '__main__':
    ratios()
    exchanges()
    even_examples()
    synthetic()
