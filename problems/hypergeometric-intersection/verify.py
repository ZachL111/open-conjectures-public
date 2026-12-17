"""Finite verification of Harremoes' intersection inequalities using integers.

The entire calculation uses directed bounds scaled by UNIT, including pi, log
and the Gaussian integral. No libraries beyond Python 3.9+ are required.
"""
from functools import lru_cache
from math import comb, isqrt

UNIT = 1 << 200
LIMIT = 40


def up(x, y):
    return (x + y - 1) // y


def atan_reciprocal(q):
    # Alternating series with 80 terms. Per-term rounding costs one unit,
    # and the tail is less than one unit even for q=5.
    terms = [((-1)**j * UNIT) // ((2*j + 1) * q**(2*j+1)) for j in range(80)]
    return sum(terms), sum(terms) + 81


a0, a1 = atan_reciprocal(5)
b0, b1 = atan_reciprocal(239)
PI_LOW, PI_HIGH = 16*a0 - 4*b1, 16*a1 - 4*b0  # Machin identity


def log_ratio(p, q):
    # log((q+p)/(q-p)) by the atanh series, 0 <= p/q <= 1/3.
    # Omitted tail <= 2*(1/3)^161/(1-1/9) < 1/UNIT.
    assert 0 <= 3*p <= q
    low = sum((2*UNIT*p**j)//(j*q**j) for j in range(1, 161, 2))
    return low, low + 81


@lru_cache(None)
def xlogx(n):
    if n < 2:
        return 0, 0
    k = n.bit_length() - 1
    a, b = log_ratio(n - 2**k, n + 2**k)
    c, d = log_ratio(1, 3)
    return n*(a + k*c), n*(b + k*d)


@lru_cache(None)
def integral(t):
    # Integral over [0,1] of exp(-t*u^2/UNIT). Odd Taylor truncation
    # gives a lower bound and even gives an upper bound by Taylor's theorem.
    lo = hi = UNIT
    left = right = UNIT
    for j in range(1, 131):
        lo, hi = lo*t//(UNIT*j), up(hi*t, UNIT*j)
        if j % 2:
            left -= up(hi, 2*j+1)
            right -= lo//(2*j+1)
            if j == 129:
                last_odd = left
        else:
            left += lo//(2*j+1)
            right += up(hi, 2*j+1)
    return last_odd, right


def normal(a, b, c, d):
    # Direct evaluation of Phi(signed square root of twice table divergence).
    if a*d == b*c:
        return UNIT//2, UNIT//2
    cells = [xlogx(x) for x in (a,b,c,d,a+b+c+d)]
    margins = [xlogx(x) for x in (a+b,c+d,a+c,b+d)]
    lo = sum(x for x,y in cells)-sum(y for x,y in margins)
    hi = sum(y for x,y in cells)-sum(x for x,y in margins)
    assert lo > 0
    ilow = integral(hi)[0]
    ihigh = integral(lo)[1]
    assert ilow > 0
    rootlow = isqrt(lo*UNIT**2 // PI_HIGH)
    roothigh = isqrt(hi*UNIT**2 // PI_LOW) + 1
    xl = rootlow*ilow//UNIT
    xh = up(roothigh*ihigh, UNIT)
    if a*d > b*c:
        return UNIT//2+xl, UNIT//2+xh
    return UNIT//2-xh, UNIT//2-xl


def run():
    tables = steps = symmetric = boundary = 0
    for N in range(2, LIMIT+1):
        for n in range(1,N):
            q = N-n
            denom = comb(N,n)
            for r in range(1,N):
                s = N-r
                total = 0
                for a in range(max(0,n-s), min(n,r)+1):
                    b,c,d = n-a,r-a,s-n+a
                    mass = comb(r,a)*comb(s,b)
                    pl,ph = normal(a,b,c,d)
                    assert total*UNIT < pl*denom <= ph*denom < (total+mass)*UNIT, (a,b,c,d)
                    tables += 1
                    symmetric += int(a*d == b*c)
                    boundary += int(min(a,b,c,d) == 0)
                    if 0 < a <= d and c <= b and a*d <= b*c:
                        gauss_end = normal(a,b,c+1,d-1)[1]
                        count_end = sum(comb(r+1,k)*comb(s-1,n-k)
                                        for k in range(max(0,n-s+1), a))
                        assert (total-count_end)*(c+1)*s == mass*a*d
                        assert denom*(pl-gauss_end) > (total-count_end)*UNIT
                        steps += 1
                    total += mass
                assert total == denom
    print('Population 2 through', LIMIT)
    print(tables, 'ordered tables with positive margins')
    print(symmetric, 'at independence,', boundary, 'with a zero cell')
    print(steps, 'oriented discrete decrements, all strictly dominated')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O')
    run()
