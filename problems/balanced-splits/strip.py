"""Rational interval check of the angular bound and exterior strip estimates."""
from fractions import Fraction as F
from math import isqrt, comb

U = 10**9
if not __debug__:
    raise RuntimeError("Run without Python's optimization flag")


def lower(x):
    assert x >= 0
    return F(isqrt(x.numerator * U * U // x.denominator), U)


def upper(x):
    return lower(x) + F(1, U)


def certify(v, V, w, W):
    """Enclose v,w by [v,V] x [w,W]. Return number of boxes visited."""
    budget = v + w - 2*v*w
    if budget >= eta:
        return 1
    t = upper((1-v)*W)
    assert t < F(1, 2)
    J = F(637, 1000)*t - F(45, 100)*t*t
    T = F(3, 2)*W
    R = 0
    for _ in range(5):
        H = (lower(1-eta-V*W+R)-J)/r
        assert H > 0
        if H*H > V:
            return 1
        A = max(0, H*(1-T)-upper(T*(V-H*H)))
        R = F(4, 5)*max(0, A*A-F(13, 4)*W*W)
    if budget+R >= eta:
        return 1
    assert V-v+W-w >= F(1, 10**7), "unresolved box"
    x, y = (v+V)/2, (w+W)/2
    if V-v >= W-w:
        return 1 + certify(v, x, w, W) + certify(x, V, w, W)
    return 1 + certify(v, V, w, y) + certify(v, V, y, W)


# A tangent certifies the scalar angular inequality.
q = F(79, 100)
terms = [F(4**j, j*j*comb(2*j, j))*q**(j-3) for j in range(2, 9)]
value = sum(terms)
slope = sum((j-3)*t/q for j, t in enumerate(terms, 2))
assert min(value-q*slope, value+(1-q)*slope) > F(8, 5)
assert F(637, 1000)**2 < 4*F(1, 10)*(F(19, 10)-F(637, 1000))

# Data agree with pair.cpp. Row 16 covers all m >= 16.
for m, k, a, p, b in [
    (7, 158, 658, 25, 152), (8, 164, 637, 24, 157),
    (9, 171, 620, 24, 165), (10, 187, 607, 22, 170),
    (11, 193, 588, 21, 176), (12, 193, 588, 21, 176),
    (13, 204, 570, 20, 184), (14, 204, 570, 20, 184),
    (15, 204, 570, 20, 184), (16, 228, 500, 17, 210)
]:
    K, c, P, q = F(k, 100), F(a, 1000), F(p, 100), F(b, 100)
    assert 0 < q < K
    assert c <= F(m*(m+1), m*m+(m-1)**2)
    assert c > P*K
    assert c*(12-q)-1-F(1, 24) >= P*K*(12-K)
    assert c >= P*(K-q) + upper(1/(q*q+F(1, 4)))
    eta = F(355, 113)**2 * F(2*m-1, 2*(4*m-1)*(2*m+1))
    assert eta < F(4, 25)
    r = F(4*m, 2*m+1)*K if m < 16 else 2*K
    print(m, certify(F(0), eta, F(0), eta), "boxes")
