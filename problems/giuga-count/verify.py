"""Rational bounds for constants and finite tests of the reciprocal criterion."""
from fractions import Fraction as Q
from math import factorial, prod


def log_interval(x):
    x = Q(x)
    if x < 1:
        a, b = log_interval(1/x)
        return -b, -a
    k = 0
    while x > 2:
        x /= 2
        k += 1

    def series(w):
        z = (w-1)/(w+1)
        a = 2*sum(z**(2*j+1)/(2*j+1) for j in range(32))
        return a, a+2*z**65/(65*(1-z*z))
    a, b = series(x)
    c, d = series(Q(2))
    return a+k*c, b+k*d


def integral_upper(t):
    # After term 40 the ratio of consecutive terms is at most t/41.
    t = Q(t)
    return (sum(t**k/(k*factorial(k)) for k in range(1, 40))
            + t**40/(40*factorial(40))/(1-t/41))


def check():
    gamma_hi = sum(Q(1, j) for j in range(1, 1001))-log_interval(1000)[0]
    assert gamma_hi < log_interval(Q(106, 59))[0]
    assert integral_upper(3) < Q('8.3')
    assert integral_upper(Q(3500, 999)) < Q('12.3')
    assert log_interval(Q(12, 88))[1]+Q('8.3')-3*Q(75, 12) < log_interval(Q('5e-6'))[0]
    assert Q('12.3')-35 < log_interval(Q('1.5e-10'))[0]
    print('Light, heavy and past moment bounds passed.')
    for a, p in [('.010', '.059'), ('.006', '5e-6'), ('.002', '1.5e-10')]:
        a, p = Q(a), Q(p)
        d = a*log_interval(a/p)[0]-a+p
        assert d > Q('.030')
        print('Tail rate times 10^6 exceeds', int(10**6*d))
    assert Q('.030')*Q('.98')*250 > log_interval(1000)[1]
    print('Final exponent strictly exceeds 1/250 before log log loss.')


def examples():
    limit = 50000
    primes = [[] for _ in range(limit+1)]
    for p in range(2, limit+1):
        if not primes[p]:
            for n in range(p, limit+1, p):
                primes[n].append(p)
    candidates = [(n, ps, sum(n//p for p in ps)) for n, ps in enumerate(primes)
                  if len(ps) > 1 and prod(ps) == n]
    for h in (-7, -2, -1, 1, 2, 7, 23, 205):
        good = []
        for n, ps, f in candidates:
            assert ((f-h) % n == 0) == all((n//p-h) % p == 0 for p in ps)
            if (f-h) % n:
                continue
            good.append(n)
            if f == h:
                a = n//ps[-1]
                assert 1 < a < h and (h-a)//sum(a//p for p in ps[:-1]) == ps[-1]
                continue
            s = 1
            for p in ps:
                assert p <= 2*s*len(ps) or (n <= 2*abs(h)*s and s*s < n)
                s *= p
        print('h =', h, 'count =', len(good), 'first =', good[:5])


def extensions():
    # Check the reductions with repeated prime factors by trial division.
    der = [0]*20001
    repeated = 0
    for n in range(2, len(der)):
        x, ps = n, {}
        i = 2
        while i*i <= x:
            while x % i == 0:
                ps[i] = ps.get(i, 0)+1
                x //= i
            i += 1
        if x != 1:
            ps[x] = 1
        m = prod(ps)
        d = n//m
        F = sum((Q(1, p) for p in ps), Q(0))
        z = sum(e*(n//p) for p, e in ps.items())
        der[n] = z
        assert d*sum(m//p for p in ps) == n*F
        for h in (-1, 1, 4, 6, 10, 21, 84):
            assert ((F-Q(h, n)).denominator == 1) == all(
                (n//p-h) % (p**e) == 0 for p, e in ps.items())
        if d == 1:
            assert z == n*F
            if len(ps) >= 3:
                p, q = sorted(ps)[-2:]
                a = n//p//q
                A = der[a]
                assert (A*p+a)*(A*q+a) == a*a+A*z
            continue
        repeated += 1
        b = d*prod(p for p, e in ps.items() if e > 1)
        c = n//b
        assert z % d == 0 and z == der[b]*c + b*der[c]
        for p in ps:
            if c % p == 0:
                assert (b*c-z*p) % (p*p) == 0
    print('Sondow and derivative reductions through', len(der)-1, 'repeated-factor cases', repeated)


if __name__ == '__main__':
    check()
    examples()
    extensions()
