"""Exact interval certificate for the boundary comparison in Section 4.

Python 3.9+, standard library only. All inputs and ranges are rational.
"""
from fractions import Fraction as Q
from functools import lru_cache
from math import isqrt, factorial

U = 1 << 150


def ceil(a, b):
    return -((-a)//b)


def atan(q):
    lo = sum((-1)**i*U//((2*i+1)*q**(2*i+1)) for i in range(55))
    return lo-1, lo+56


a, b = atan(5)
c, d = atan(239)
PI0, PI1 = 16*a-4*d, 16*b-4*c


def log_unit(p, q):
    # 0 <= p/q <= 1/3. Return bounds on U*log((q+p)/(q-p)).
    assert 0 <= 3*p <= q
    lo = hi = p*U//q
    hi += 1
    low = high = 0
    for j in range(1, 110, 2):
        low += 2*lo//j
        high += ceil(2*hi, j)
        lo = lo*p*p//(q*q)
        hi = ceil(hi*p*p, q*q)
    return low, high+1


L2, H2 = log_unit(1, 3)


@lru_cache(None)
def log_bounds(x):
    assert x > 0
    if x < 1:
        a, b = log_bounds(1/x)
        return -b, -a
    p, q = x.numerator, x.denominator
    r = (p//q).bit_length()-1
    q <<= r
    a, b = log_unit(p-q, p+q)
    return a+r*L2, b+r*H2


@lru_cache(None)
def divergence(i, r, z):
    # Return rational bounds on U*D(i). All coefficients below are positive.
    terms = []
    if r:
        lo = hi = Q(0)
        terms.append((1/r, 1+r*z))
        if i:
            terms.append((1/r-i, 1-r*i))
    else:
        lo = hi = (z-i)*U
    if i:
        terms.append((i, i/z))
    for weight, arg in terms:
        assert weight > 0
        a, b = log_bounds(arg)
        lo += weight*a
        hi += weight*b
    return lo, hi


def integral(t):
    # U times integral_0^1 exp(-t*x*x/U) dx. Terms 0..109 below, 0..110 above.
    low = high = lo = hi = U
    for j in range(1, 111):
        lo = lo*t//(j*U)
        hi = ceil(hi*t, j*U)
        if j % 2:
            low -= ceil(hi, 2*j+1)
            high -= lo//(2*j+1)
            if j == 109:
                lower = low
        else:
            low += lo//(2*j+1)
            high += ceil(hi, 2*j+1)
    return lower, high


@lru_cache(None)
def normal(i, r, z):
    if i == z/(1+r*z):
        return U//2, U//2
    a, b = divergence(i, r, z)
    lo, hi = max(0, a//1), ceil(b.numerator, b.denominator)
    left = integral(hi)[0]
    right = integral(lo)[1]
    assert 0 < left <= right
    low = isqrt(lo*U**2//PI1)*left//U
    high = ceil((isqrt(hi*U**2//PI0)+1)*right, U)
    if i > z/(1+r*z):
        return U//2+low, U//2+high
    return U//2-high, U//2-low


def cells(a, b, c, d, depth=0):
    # Enclose every parameter pair in [a,b] x [c,d] with monotone corners.
    if (1+c)*normal(1,a,d)[0] > normal(2,b,c)[1]+d*normal(0,b,c)[1]:
        return 1, depth
    assert depth < 40
    if (b-a)*(1+c) > 2*(d-c)/c or 3*(b-a) >= 1:
        m = (a+b)/2
        i, j = cells(a,m,c,d,depth+1), cells(m,b,c,d,depth+1)
    else:
        m = (c+d)/2
        i, j = cells(a,b,c,m,depth+1), cells(a,b,m,d,depth+1)
    return i[0]+j[0], max(i[1],j[1])


def large_z():
    # l <= n in each line. Bounds for D2, C and dD2/dlog(z) at z=16.
    for n, delta, c in [(3,27,109), (4,89,79), (5,148,63),
                        (7,248,51), (11,390,38)]:
        r = Q(1, n)
        d, v = Q(delta,100), Q(c,100)
        assert divergence(2,r,Q(16))[0] > d*U
        assert (Q(16)/(1+16*r)-2)*(Q(277,100)-v) > d
        upper = 1+(Q(278,100)-v)/d
        exp_low = sum((2*v)**j/factorial(j) for j in range(12))
        assert upper < Q(19,20)**2*exp_low
    assert log_bounds(Q(3))[0] > Q(109,100)*U
    assert 2*L2 > Q(138,100)*U
    assert Q(277,100)*U < 4*L2 <= 4*H2 < Q(278,100)*U
    print('Large-z groups checked: 5')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O')
    large_z()
    results = [cells(Q(0),Q(1,3),Q(2)**j,Q(2)**(j+1)) for j in range(-6,4)]
    print('Rectangles by dyadic strip:', *(v[0] for v in results))
    print('Total rectangles:', sum(v[0] for v in results))
    print('Maximum depth:', max(v[1] for v in results))
    print('Distinct normal enclosures:', normal.cache_info().currsize)

