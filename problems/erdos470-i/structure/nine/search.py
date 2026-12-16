"""Odd weird numbers on the bases 315 and 1155. Integer computations only."""
from math import isqrt, prod
from bisect import bisect_left

if not __debug__:
    raise RuntimeError("This proof checker requires Python assertions.")


def prime(q):
    return q >= 2 and all(q % k for k in range(2, isqrt(q)+1))


def primes_through(n):
    table = bytearray(b'\1') * (n+1)
    for q in range(2, isqrt(n)+1):
        if table[q]:
            table[q*q:n+1:q] = b'\0' * (1 + (n-q*q)//q)
    return [q for q in range(2, n+1) if table[q]]


primes = primes_through(200000)


def interval_primes(l, u):
    i = bisect_left(primes, l)
    while i < len(primes) and primes[i] <= u:
        yield primes[i]
        i += 1
    for p in range(max(l, 200001), u+1):
        if prime(p):
            yield p


def divisors(n):
    return [k for k in range(1,n+1) if n % k == 0]


def subset_bits(D, cutoff=0):
    s = 1
    for c in D:
        if not cutoff or c < cutoff:
            s |= s << c
    return s if not cutoff else s & ((1 << cutoff)-1)


def pair_checks(h, p, q):
    ds = divisors(h)
    sig = sum(ds)
    A = 12*h
    assert p < q and p <= sig and 28*q <= 80*h
    # Three small layers have spacing at most six.
    coins = sorted(d*x for x in (1,p,q) for d in ds)
    subtotal = 0
    for d in coins:
        assert d <= subtotal + 6
        subtotal += d
    assert subtotal == sig*(1+p+q)
    # End intervals for a full layer of proper coefficients at pq.
    assert subtotal - 2*A + 1 >= 2*p*q
    assert (subset_bits(coins,80*h)>>A)==(1<<(80*h-A))-1
    m = h*p*q
    s = (sig*(1+p)*(1+q) - m)
    assert s >= 2*A + 6
    # Repeat either prime. Test complete residues using the other two layers.
    for r, t in ((p, q), (q, p)):
        B = sig*(1+t)
        S = subset_bits(ds)
        bits = 0
        for a in range(30):
            if S >> a & 1:
                shift = (a*t) % r
                bits |= S << shift
        mask = (1 << r)-1
        folded = 0
        while bits:
            folded |= bits & mask
            bits >>= r
        assert folded == mask and r*A+B <= s-A+1
