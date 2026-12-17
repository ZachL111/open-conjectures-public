"""Finite checks for Odd powerful numbers with two odd primes in the divisor sum.

Python 3.9 or later, standard library only.  Run python3 -IB check.py.
No primality assertion depends on a probable-prime test.
"""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from math import gcd, isqrt, prod

if not __debug__:
    raise RuntimeError("Enable assertions")


def sieve(limit):
    good = bytearray([1]) * (limit + 1)
    good[0] = good[1] = 0
    for p in range(2, isqrt(limit) + 1):
        if good[p]:
            good[p*p::p] = bytes((limit-p*p)//p + 1)
    return [p for p in range(2, limit+1) if good[p]]


LIMIT = 10000
PRIMES = sieve(20000)
ODD = PRIMES[1:]
BASES = [p for p in ODD if p < LIMIT]
SMALL = prod(PRIMES[:1200])
LENGTHS = [m for m in ODD if m <= 7000]


def geometric(p, m):
    return (p**m - 1) // (p - 1)


@lru_cache(None)
def ratio_log(a, b, k):
    """Lower approximation to 2**k times log(a/b), with 1 <= a/b <= 2."""
    assert b <= a <= 2*b
    x, y = a-b, a+b
    assert 3*x <= y
    u = (x << k) // y
    count = (k+2)//3
    z = 0
    for j in range(count):
        z += u // (2*j+1)
        u = u*x*x // (y*y)
    return 2*z


@lru_cache(None)
def integer_log(x, bits):
    """Within one of 2**bits times log x."""
    a = x.bit_length()-1
    d = 1 << a
    k = bits+32
    count = (k+2)//3
    assert (a+1)*(5*count+1) < 1 << 31
    z = a*ratio_log(2, 1, k) + ratio_log(x, d, k)
    return (z + (1 << 31)) >> 32


def constants():
    f = Fraction
    c = f(389, 4000)
    assert 3*f(1463, 4000)-1 == c
    assert f(3, 2)*(f(1586, 1000)+f(1, 1000)) < f(12, 5)
    assert c-f(1, 127)-f(12, 5*4*127) > f(1, 12)
    assert c-f(3, 126)-f(12, 5*4*127) > f(1, 15)
    assert c-f(3, 126)-f(12, 5*127) > 0
    assert f(30, 29)**74 > 12 and f(30, 29)**33 > 3
    assert 74+33+12+8 <= 130
    assert sum(p < 100 for p in ODD) == 24
    medium = 2*(sum(11 <= p < 127 for p in ODD) + 4 + 6)
    assert medium == 72
    assert 24+medium+28+130 <= 255
    assert 10001 == 73*137
    X = 10003
    tail = f(8, X) + medium*(f(1, X)+f(2, X**2))
    assert tail < f(8, 1000)
    assert f(15, 8)/(1-f(8, 1000)-f(130, LIMIT)) < f(999, 500)
    assert f(999, 500)*(1-f(8, 1000)) > f(1982, 1000)
    assert f(14, 10)*30**9*6**5*10**6 < 10**24
    assert f(14, 10)*30**8*5**5*10**4 < 10**21
    assert c*7500 > 10+2*350+f(12, 5)
    assert c*24 > 2+(10+f(12, 5))/350
    # All endpoints in these logarithm tests are thousandths.
    for x, lower, upper in [(2, 693, 694), (3, 1000, 1100),
                             (10, 2300, 2310), (350, 5000, 6000),
                             (20000, 9000, 10000), (576, 6000, 7000)]:
        z = integer_log(x, 70)
        assert lower*2**70 < 1000*(z-1)
        assert 1000*(z+1) < upper*2**70
    assert 1660*693 > 1150000 and 10850*693 > 7500000
    assert 510*693 > 350000 and 500*694 < 350000
    assert 3**7000 > 1 << 10850
    assert 10**47*125**2 < 10**54
    assert 10**22*2000*125 < 10**28
    for bits, Rmax, U, target in STAGES:
        assert 20000*Rmax**2 < U
        x = 3456*4096*Rmax
        assert (bits*694)*2**70 + 1000*(integer_log(x, 70)+1) < target*1000*2**70
    print("Checked arithmetic constants, 6 logarithm boxes and 3 lattice scales")


def prefixes():
    # The upper bound at the third prime includes 253 primes counting it.
    # Taking further primes in increasing order maximizes the bound.
    assert len(ODD) > len(BASES)+253
    num = [prod(ODD[k:k+253]) for k in range(len(BASES))]
    den = [prod(x-1 for x in ODD[k:k+253]) for k in range(len(BASES))]

    def passes(a, b, k):
        return 1000*a*b*num[k] >= 1982*(a-1)*(b-1)*den[k]

    triples = []
    for i, a in enumerate(BASES[:-2]):
        if not passes(a, BASES[i+1], i+2):
            break
        for j in range(i+1, len(BASES)-1):
            b = BASES[j]
            if not passes(a, b, j+1):
                break
            for k in range(j+1, len(BASES)):
                if not passes(a, b, k):
                    break
                triples.append((a, b, BASES[k]))
    print("Admissible triples and coordinate maxima", len(triples),
          *(max(a) for a in zip(*triples)))
    return triples


def collision_test():
    bound = LIMIT**127
    assert 3**1100 > bound
    seen = set()
    for p in BASES:
        for ell in ODD:
            value = geometric(p, ell)
            if value >= bound:
                break
            assert value not in seen
            seen.add(value)
    print("Distinct short-comparison values", len(seen))


@lru_cache(None)
def pure(p, bits):
    """Superset of the primes q occurring alone at p, with q <= 2**bits."""
    vals = []
    if p == 3:
        vals.append(11)  # G_5(3) = 121
    for k in ODD:
        q = geometric(p, k)
        if q > 1 << bits:
            break
        if q <= PRIMES[1199]:
            if q in PRIMES:
                vals.append(q)
        elif gcd(q, SMALL) == 1 and pow(2, q-1, q) == 1:
            vals.append(q)
    assert 3**(ODD[-1]-1) > 1 << bits
    return vals


@lru_cache(None)
def remove_small(q):
    d = q-1
    small = []
    for s in PRIMES:
        if s > LIMIT:
            break
        if d % s == 0:
            if s > 2:
                small.append(s)
            while d % s == 0:
                d //= s
    return d, small


def residual(p, q, m):
    x = geometric(p, m)
    assert x % q == 0
    while x % q == 0:
        x //= q
    if x <= 1 << 500 or gcd(x, SMALL) > 1:
        return False
    # Since r > 2**500, a residual below 2**1000 must itself be prime.
    return x >= 1 << 1000 or pow(2, x-1, x) == 1


@lru_cache(None)
def possible_mixed(p, q):
    if p == q:
        return False
    if p % q == 1:
        return residual(p, q, q)
    d, small = remove_small(q)
    if pow(p, d, q) == 1:
        return True
    for ell in small:
        # A mixed value exceeds q * 2**500.
        if ell*p.bit_length() <= 500 + q.bit_length()-1:
            continue
        if pow(p, ell, q) == 1 and residual(p, q, ell):
            return True
    return False


def large_prime(triples):
    tested = 0
    for t in triples:
        for u in t:
            a, b = (p for p in t if p != u)
            for q in pure(u, 1660):
                tested += 1
                assert not possible_mixed(a, q)
                assert not possible_mixed(b, q)
    count = sum(len(pure(p, 1660)) for p in {x for t in triples for x in t})
    print("Larger-prime case, pure candidates and placements", count, tested)


@lru_cache(None)
def values(p):
    out = {}
    for m in LENGTHS:
        x = p**m
        if x > 1 << 10850:
            break
        out[m] = (x-1)//(p-1)
    return out


@lru_cache(None)
def allowed(p, m):
    # Prime lengths k such that G_m(p) is 0 or 1 modulo k.
    possible = set()
    for k in LENGTHS:
        if p % k == 1:
            ok = m % k in (0, 1)
        else:
            z = pow(p, m, k)
            ok = z == 1 or z == p % k
        if ok:
            possible.add(k)
    return possible


def supported(x, y):
    """Every prime divisor of x divides y."""
    while x > 1:
        g = gcd(x, y)
        if g == 1:
            return False
        x //= g
    return True


def paired_mixed(triples):
    pairs = sorted({pair for t in triples for pair in combinations(t, 2)})
    count = one = both = 0
    for p, s in pairs:
        a, b = values(p), values(s)
        count += len(a)*len(b)
        for n, y in b.items():
            for m in allowed(s, n):
                if m not in a:
                    continue
                one += 1
                if n not in allowed(p, m):
                    continue
                both += 1
                x = a[m]
                g = gcd(x, y)
                assert g == 1 or not (supported(x, g) and supported(y, g))
    print("Base pairs and length pairs, before and after each screen",
          len(pairs), count, one, both)


@lru_cache(None)
def multiples(p, q):
    return [v for m, v in values(p).items() if q % m in (0, 1) and v % q == 0]


def one_mixed(triples):
    tests = both = 0
    for t in triples:
        for p in t:
            a, b = (v for v in t if v != p)
            for q in pure(a, 510):
                for x in multiples(p, q):
                    for r in pure(b, 510):
                        tests += 1
                        if q == r or x % r:
                            continue
                        both += 1
                        assert not supported(x, q*r)
    count = sum(len(pure(p, 510)) for p in {x for t in triples for x in t})
    print("Single mixed coordinate, pure candidates, tests and double hits",
          count, tests, both)


# Each row is (log precision in bits, R upper bound,
#              bound on the original coefficients, H_min upper bound).
STAGES = ((2520, 10**54, 10**113, 2000),
          (1470, 10**28, 10**61, 1150),
          (432, 1150, 10**11, 350))


@lru_cache(None)
def valuations(x):
    assert 1 < x < LIMIT
    v = {}
    for p in PRIMES:
        if p*p > x:
            break
        while x % p == 0:
            v[p] = v.get(p, 0)+1
            x //= p
    if x > 1:
        v[x] = 1
    return v


def independent(xs):
    # Fraction-free row elimination on prime valuations.
    out = []
    pivots = {}
    for x in xs:
        a = valuations(x)
        while a:
            j = max(a)
            if j not in pivots:
                pivots[j] = a
                out.append(x)
                break
            b = pivots[j]
            t = {p: a.get(p, 0)*b[j] - b.get(p, 0)*a[j] for p in set(a)|set(b)}
            a = {p: c for p, c in t.items() if c}
    assert prod(sum(valuations(x).values()) for x in xs) <= 4096
    return tuple(out)


def gram_data(rows, certify=False):
    # Bareiss elimination on the lower triangle of the Gram matrix.
    n = len(rows)
    D = [1]
    M = [[sum(x*y for x, y in zip(a, b)) for b in rows] for a in rows]
    for k in range(n):
        z = M[k][k]
        if z == 0:
            return None, None
        for i in range(k+1, n):
            row = M[i]
            t = row[k]
            for j in range(k+1, i+1):
                a = z*row[j] - t*M[j][k]
                if certify:
                    assert a % D[-1] == 0
                row[j] = a//D[-1]
        D.append(z)
    return D, M


def determinant(A):
    n = len(A)
    M = [row[:] for row in A]
    sign = prev = 1
    for j in range(n-1):
        i = next(t for t in range(j, n) if M[t][j])
        if i != j:
            M[i], M[j] = M[j], M[i]
            sign = -sign
        z = M[j][j]
        for i in range(j+1, n):
            for k in range(j+1, n):
                num = M[i][k]*z - M[i][j]*M[j][k]
                assert num % prev == 0
                M[i][k] = num//prev
        prev = z
    return sign*M[-1][-1]


def shorten(rows, T):
    # Lattice reduction at an intermediate scale. The integer search
    # only proposes a matrix T. Its output is verified from scratch.
    n = len(rows)
    D, M = gram_data(rows)
    if D is None:
        return
    k = 1
    while k < n:
        row = M[k]
        j = k-1
        v = D[k]
        t = row[j]
        if abs(t+t) > v:
            q = (t+t+v)//(v+v)
            t -= q*v
            row[j] = t
            for i in range(j):
                row[i] -= q*M[j][i]
            T[k] = [x-q*y for x, y in zip(T[k], T[j])]
        a, b = D[j], D[k+1]
        dd = a*b+t*t
        if 2*dd < v*v:
            D[k] = dd//v
            for i in range(k+1, n):
                s = M[i]
                u, w = s[j], s[k]
                s[j] = (a*w+t*u)//v
                s[k] = (b*u-t*w)//v
            for i in range(j):
                row[i], M[j][i] = M[j][i], row[i]
            T[j], T[k] = T[k], T[j]
            k = max(1, j)
        else:
            for j in range(k-2, -1, -1):
                v, t = D[j+1], row[j]
                if abs(t+t) > v:
                    q = (t+t+v)//(v+v)
                    row[j] -= q*v
                    for i in range(j):
                        row[i] -= q*M[j][i]
                    T[k] = [x-q*y for x, y in zip(T[k], T[j])]
            k += 1


def lift(T, L):
    return [a+[sum(x*y for x, y in zip(a, L))] for a in T]


def search(L, bits):
    # Progressively increase the scale. Drop trailing bits in the
    # intermediate matrices to keep the proposed changes inexpensive.
    n = len(L)
    T = [[int(i == j) for i in range(n)] for j in range(n)]
    step = 9*n
    for j in range(bits % step or step, bits+1, step):
        low = [x >> (bits-j) for x in L]
        B = lift(T, low)
        cut = max(0, (j-step)//n-12)
        if cut:
            B = [[x >> cut for x in row] for row in B]
        shorten(B, T)
    return T


@lru_cache(None)
def certify(xs, bits, U):
    L = [integer_log(x, bits) for x in xs]
    T = search(L, bits)
    assert abs(determinant(T)) == 1
    D, _ = gram_data(lift(T, L), certify=True)
    assert D[-1] == 1+sum(x*x for x in L)
    assert all(a > (10**6*U)**2*b for a, b in zip(D[1:], D))
    return len(xs)


def lattices(triples):
    for bits, _, U, _ in STAGES:
        counts = Counter()
        for a, b, c in triples:
            xs = independent((a, a-1, b, b-1, c, c-1))
            counts[certify(xs, bits, U)] += 1
        print("Precision, lattice tests and ranks", bits, sum(counts.values()),
              sorted(counts.items()), flush=True)


def cubic_odd_part(p):
    # Odd part of (p+1)(p**2+1).
    u = p+1
    while u % 2 == 0:
        u //= 2
    return u*((p*p+1)//2)


def prime_factors(x):
    assert 1 <= x < 5*10**7 < PRIMES[-1]**2
    for p in PRIMES:
        if p*p > x:
            break
        if x % p == 0:
            yield p
            while x % p == 0:
                x //= p
    if x > 1:
        yield x


def powerful():
    f = Fraction
    assert f(7, 10)**2 < f(1, 2)
    assert f(68, 7*LIMIT) < f(1, 1000)
    assert f(130, LIMIT)+f(8, 1000)+f(1, 1000) <= f(22, 1000)
    assert f(15, 8) < f(77, 40) < 2*(1-f(22, 1000))
    assert 1000*(integer_log(5*10**7, 70)+1) < 18000*2**70
    assert f(389, 4000)*500 > 10+36+f(12, 5)
    assert 3**46 > 10**20
    # Factor the odd parts of p+1 and p**2+1 separately.
    single = []
    double = []
    for p in BASES:
        a = p+1
        while a % 2 == 0:
            a //= 2
        b = (p*p+1)//2
        assert a*b == cubic_odd_part(p)
        primes = set(prime_factors(a)) | set(prime_factors(b))
        if len(primes) == 1:
            single.append((p, prod(primes)))
        if len(primes) == 2:
            double.append((p, prod(primes)))
    assert single == [(3, 5), (7, 5)]
    print("Exceptional bases tested, single and double supports",
          len(BASES), len(single), len(double))

    # Test every ordinary base and length up to the proved limit.
    index_max = f(1)
    checks = 0
    for _, support in double:
        eligible = set()
        for t in BASES:
            if supported(cubic_odd_part(t), support):
                eligible.add(t)
            for m in ODD:
                if m >= 500:
                    break
                checks += 1
                if supported(geometric(t, m), support):
                    eligible.add(t)
        index = prod(f(t, t-1) for t in eligible)
        assert index <= f(15, 8)
        index_max = max(index_max, index)
    print("Ordinary tests at double supports and maximum product",
          checks, index_max)

    # The remaining small exceptional bases are supported on 5.
    # K=G_5(p) must contain both odd primes. An additional ordinary
    # value x must contain the prime different from 5.
    count = tests = first = 0
    for p in BASES:
        if p % 5 != 1:
            continue
        count += 1
        K = geometric(p, 5)
        assert K < 10**20
        for t in BASES:
            if t == p:
                continue
            for m in ODD:
                if m > 45:
                    break
                tests += 1
                x = geometric(t, m)
                if supported(x, K):
                    first += 1
                    assert not supported(K, 5*x)
    print("Length-five bases, comparison tests and first passes", count, tests, first)

    for p in (3, 7):
        for m in (3, 5):
            assert ((p**4+1)//2) % geometric(5, m)
    assert geometric(5, 7) > (7**4+1)//2
    n = 3**3*5**2*7**3
    assert geometric(3, 4)*geometric(5, 3)*geometric(7, 4) > 2*n
    b = 3**2*5**2*7**2
    ds = (3, 9, 25, 45, 49, 63, 75, 105, 147, 175, 225)
    assert len(set(ds)) == len(ds)
    assert all(0 < d < b and b % d == 0 for d in ds)
    assert sum(ds) == prod(geometric(p, 3) for p in (3, 5, 7))-2*b == 921
    print("Abundant divisor, represented divisor and certificate length", n, b, len(ds))


def main():
    constants()
    triples = prefixes()
    collision_test()
    lattices(triples)
    large_prime(triples)
    paired_mixed(triples)
    one_mixed(triples)
    powerful()


if __name__ == "__main__":
    main()
