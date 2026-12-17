"""Finite checks only. Requires Python 3.10+, standard library and assertions."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations
from math import gcd, prod

if not __debug__:
    raise RuntimeError("Run without -O")


def table(limit):
    """Sieve including multiplicity. Check against an independent recurrence."""
    D, rad, spf = [0]*(limit+1), [1]*(limit+1), [0]*(limit+1)
    sq, good, primes = [True]*(limit+1), [True]*(limit+1), []
    for p in range(2, limit+1):
        if spf[p]:
            continue
        primes.append(p)
        for n in range(p, limit+1, p):
            if not spf[n]:
                spf[n] = p
            rad[n] *= p
        power, k = p, 1
        while power <= limit:
            for n in range(power, limit+1, power):
                D[n] += n // p
                if k == 2:
                    sq[n] = False
                if k == p:
                    good[n] = False
            k += 1
            power *= p
    for n in range(2, limit+1):
        p = spf[n]
        assert D[n] == n//p + p*D[n//p]
        if sq[n]:
            assert gcd(n, D[n]) == 1
        assert n % rad[n] == 0 and D[n] % (n//rad[n]) == 0
    return D, rad, spf, sq, good, primes


D, rad, spf, sq, good, primes = table(200000)
N = 10000
assert max(D[:N+1]) < len(D)
counts = [0]*6
for n in range(2, N+1):
    d, r = D[n], D[n]//(n//rad[n])
    assert r > 0 and d % r == 0
    assert not good[d] or (good[n] and good[r])
    if good[n]:
        assert good[d] == good[r]
    row = (sq[n] and sq[d], sq[d], good[d], good[n] and not good[d],
           good[r], good[r] and not good[d])
    counts = [x+y for x, y in zip(counts, row)]
print("through 10000, n>=2: squarefree pair, squarefree D, U(D), U(n)-U(D), U(R), U(R)-U(D)")
print(*counts)


def packing():
    checked = 0
    for p in (2, 3, 5, 7, 11, 13, 17, 19):
        buckets = defaultdict(list)
        for a in range(2, 10001):
            if sq[a] and a % p:
                k, j = a.bit_length()-1, spf[a].bit_length()-1
                r = D[a]*pow(a, -1, p*p) % (p*p)
                buckets[k, j, r].append(F(D[a], a))
        for (k, j, _), vals in buckets.items():
            vals.sort()
            A, Q = 2**k, 2**j
            assert (len(vals)-1)*p*p*Q <= 4*A*A*14
            for x, y in zip(vals, vals[1:]):
                assert x < y and (y-x)*4*A*A >= p*p
                assert (y.numerator*x.denominator - x.numerator*y.denominator) % (p*p) == 0
                checked += 1
    print("ordered neighbor gaps checked:", checked)


def first_hit(qs, p, W):
    a = 1
    for i, q in enumerate(qs):
        if a*q*W >= p:
            assert a*W < p
            return i, a*q
        a *= q
    raise AssertionError("product too small")


def crossing():
    cases = [0]*3
    for k in range(3, 7):
        for t in combinations(primes[:10], k):
            qs = list(reversed(t))
            for p in primes[:40]:
                for W in (F(6, 5), F(2)):
                    if p <= W or prod(qs) <= p*W*qs[0]:
                        continue
                    i, a = first_hit(qs, p, W)
                    if a >= p*W:
                        cases[0] += 1
                        continue
                    j, b = first_hit(qs[:i]+qs[i+1:], p, W)
                    assert i <= j
                    if b >= p*W:
                        cases[1] += 1
                        continue
                    assert j+2 < k
                    V = prod(qs[i+1:j+2])
                    assert V/W**2 <= qs[i] <= V*W**2
                    cases[2] += 1
    assert all(cases)
    print("first crossing, omission succeeds, comparable block:", *cases)


def subsets(items):
    for k in range(len(items)+1):
        yield from combinations(items, k)


def ramanujan(k, m):
    s = 1
    for p in primes:
        if k == 1:
            break
        if k % p:
            continue
        e = 1
        while k % p == 0:
            e *= p
            k //= p
        s *= (e if m % e == 0 else 0) - (e//p if m % (e//p) == 0 else 0)
    assert k == 1
    return s


def sieve(t, Y, name):
    # Exact character order grouping via Ramanujan sums.
    base = [p for p in primes if p*p <= Y and p**t(p) <= Y]
    ds = [(prod(s), prod(p**t(p) for p in s), (-1)**len(s)) for s in subsets(base)]
    tests, errors = 0, 0
    for n in range(1, 2001):
        true = all(n % p == 0 or D[n] % p**t(p) for p in base)
        calc, tail = 0, 0
        for d, M, mu in ds:
            if M > Y*Y or gcd(n, d) > 1:
                continue
            event = int(D[n] % M == 0)
            if M <= Y:
                v = D[n]*pow(n, -1, M) % M
                assert sum(ramanujan(k, v) for k in range(1, M+1)
                           if M % k == 0) == M*event
                tests += 1
                calc += mu*event
            else:
                tail += event
        assert abs(calc-int(true)) <= tail
        errors += int(calc != true)
    assert errors
    print(name, "Fourier checks:", tests, "nonzero truncation errors bounded:", errors)


def constants():
    # Rational enclosures. Each omitted product loses at most the sum of its local losses.
    U, G, R, V = [F(1)]*4
    for p in primes[:6]:
        a = F(1, p)
        U *= 1-a**p
        G *= 1-(2-a)*a**p
        R *= 1-(1-a)*(a**p+a**(2*p-1)/(1-a**p))
        V *= 1-a**(p+1)
    tail = 3*F(1, 14)**14/(1-F(1, 14))
    assert U-G-tail > 1-V+tail
    for name, val, digits in (
            ("G", G, 58608065), ("1-G", 1-G, 41391935),
            ("U-G", U-G, 13590958), ("R", R, 76966568),
            ("R-G", R-G, 18358503), ("V", V, 86414207),
            ("1-V", 1-V, 13585793), ("G/U", G/U, 81175704)):
        assert abs(val-F(digits, 10**8)) + 5*tail < F(1, 2*10**8)
        print(name, "rounded:", f"0.{digits:08d}")
    # Products with squared thresholds: certified tail from 2 sum n^(-2).
    for name, b in (("squarefree pair", lambda _: 1),
                    ("squarefree D", lambda p: min(p-1, 2))):
        C = F(1)
        for p in primes:
            if p > 1000:
                break
            a = F(1, p)
            C *= 1-a**(b(p)+1)-(1-a)*a**2
        lo = ((C-F(2, 1000))*10**5).__floor__()
        hi = (C*10**5).__ceil__()
        print(name, "density strictly between", f"0.{lo:05d}", "and", f"0.{hi:05d}")


def order_six():
    # Compare the finite Euler identity in Q[s]/(s^2+3) with its subset expansion.
    def mul(x, y):
        a, b = x
        c, d = y
        return a*c-3*b*d, a*d+b*c

    def times(xs):
        z = F(1), F(0)
        for x in xs:
            z = mul(z, x)
        return z

    # At order 6, the average over its two units is exactly 1/2.
    assert all(p*pow(p, -1, 6) % 6 == 1 and pow(p, -1, 6) == p % 6
               for p in primes[2:])
    for b, t in ((lambda _: 1, lambda _: 2),
                 (lambda p: min(p-1, 2), lambda _: 2),
                 (lambda p: p-1, lambda p: p)):
        h = {}
        for p in primes[2:9]:
            u = F(1, 2*p), F(1 if p % 6 == 1 else -1, 2*p)
            parts = [times([u]*j) for j in range(b(p)+1)]
            h[p] = tuple(map(sum, zip(*parts)))
        left = times((a-F(1, p**t(p)), c) for p, (a, c) in h.items())
        terms = [times((-F(1, p**t(p)), F(0)) if p in s else h[p] for p in h)
                 for s in subsets(h)]
        assert left == tuple(map(sum, zip(*terms))) and left[0] > 0
    print("order-six Euler identities: 3 tests with 128 subsets each")


packing()
crossing()
sieve(lambda _: 2, 150, "square thresholds")
sieve(lambda p: p, 3300, "prime thresholds")
constants()
order_six()



def prime_pairs():
    cases, pairs = 0, 0
    for n in range(2, N+1):
        if spf[D[n]] == D[n]:
            assert sq[n] and spf[n] != n
        if not sq[n] or spf[n] == n:
            continue
        m, q = n, 1
        while m > 1:
            q = spf[m]
            m //= q
        m = n//q
        assert D[m]*q+m == D[n] and gcd(m, D[m]) == 1
        if spf[D[n]] == D[n]:
            pairs += 1
            assert m*D[m] % 2 == 0
        cases += 1
    for p in primes[:100]:
        v = F(2, p+1)
        assert v*F(p, p-1) + (1-v)*F(p*(p-2), (p-1)**2) == F(p*p, p*p-1)
    for m in range(2, 120):
        if sq[m]:
            for p in primes[:20]:
                roots = sum((q*(D[m]*q+m)) % p == 0 for q in range(p))
                assert roots == (1 if m*D[m] % p == 0 else 2)
    print("largest prime decompositions checked:", cases, "prime values:", pairs)
    print("local singular-series means verified for first 100 primes")


prime_pairs()
