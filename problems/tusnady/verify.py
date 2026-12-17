"""Integer certificates for the Reiczigel-Rejto-Tusnady conjecture.

Python 3.9+, standard library. The Machin, atanh and Gaussian integral
bounds adapt the interval verifier in ../hypergeometric-intersection/.
"""
from functools import lru_cache
from math import comb, isqrt

S = 1 << 288
M = 10**13
CUT = 10355 * 10**8
LO = 1035972832220
HI = 1035972832222


def ceildiv(a, b):
    return -((-a) // b)


def atan(q):
    # An even number of terms gives a lower bound. Floor per term; the
    # first omitted term has magnitude below a unit of the fixed scale.
    lower = sum(((-1)**i * S) // ((2*i + 1)*q**(2*i+1)) for i in range(100))
    return lower, lower + 101


a, b = atan(5)
c, d = atan(239)
PILO, PIHI = 16*a - 4*d, 16*b - 4*c


def logseries(p, q):
    # log((q+p)/(q-p)). Error from omitted terms at most 2*3^-201/(1-1/9).
    assert 0 <= 3*p <= q
    lower = sum(2*S*p**j // (j*q**j) for j in range(1, 201, 2))
    return lower, lower + 101


L2, U2 = logseries(1, 3)


@lru_cache(None)
def xlogx(x):
    # x is a strictly positive integer. Reduce to [1, 2) by powers of two.
    k = x.bit_length() - 1
    u, v = logseries(x - 2**k, x + 2**k)
    return x*(u + k*L2), x*(v + k*U2)


def integral(t):
    # Integrate exp(-t*x^2/S) from 0 to 1 with lower and upper Taylor sums.
    lo = hi = left = right = S
    for j in range(1, 321):
        lo, hi = lo*t // (S*j), ceildiv(hi*t, S*j)
        if j % 2:
            left -= ceildiv(hi, 2*j+1)
            right -= lo // (2*j+1)
            if j == 319:
                lower = left
        else:
            left += lo // (2*j+1)
            right += ceildiv(hi, 2*j+1)
    return lower, right


def qbounds(n, v, shift):
    # q_n(v - shift/M), with all intermediate bounds rounded outward.
    x = n*M
    y = v*M - shift
    assert 0 < y < x
    a, b = xlogx(x+y)
    c, d = xlogx(x-y)
    e, f = xlogx(x)
    lo = (a+c-2*f) // (2*M)
    hi = ceildiv(b+d-2*e, 2*M)
    assert 0 < lo <= hi
    il = integral(hi)[0]
    ih = integral(lo)[1]
    assert 0 < il <= ih
    rl = isqrt(lo*S*S // PIHI)
    rh = isqrt(hi*S*S // PILO) + 1
    return S//2 - ceildiv(rh*ih, S), S//2 - rl*il // S


def main():
    checked = exceptional = 0
    for n in range(2, 100):
        tail = 0
        for k in range(n, (n+1)//2, -1):
            tail += comb(n, k)
            v = 2*k - n - 1
            assert v >= 1
            # p = tail / 2**n, S is divisible by 2**n.
            p = tail * (S >> n)
            assert qbounds(n, v, 0)[1] < p
            if (n, k) != (10, 10):
                assert p < qbounds(n, v, CUT)[0], (n, k)
            else:
                assert qbounds(n, v, LO)[1] < p < qbounds(n, v, HI)[0]
                exceptional += 1
            checked += 1
    assert (checked, exceptional) == (2450, 1)
    print("All 2450 off-center upper-tail cases for 2 <= n <= 99 passed.")
    print("2449 cases have displacement strictly between 0 and 0.10355.")
    print("At n=k=10 the displacement lies in (0.1035972832220, 0.1035972832222).")


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    main()
