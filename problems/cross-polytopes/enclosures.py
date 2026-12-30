"""Outward-rounded integer arithmetic for two checks of the quadrature.

Run with Python 3.9+ and no optimization flags. Root guesses come from
check.py. The sign checks here certify the intervals independently of the
accuracy of the floating-point guesses. See Checks.md for the estimates.
"""
from fractions import Fraction as F
from itertools import combinations
from math import comb, factorial

from check import nodes


if not __debug__:
    raise RuntimeError("These tests require assertions (do not run with -O).")

S = 1 << 128
P = 32
K = 56


class Interval:
    """Closed interval whose endpoints are integer multiples of 1/S."""
    __slots__ = ("l", "u")

    def __init__(self, l, u=None):
        self.l = l
        self.u = l if u is None else u
        assert self.l <= self.u

    def __add__(self, other):
        return Interval(self.l + other.l, self.u + other.u)

    def __sub__(self, other):
        return Interval(self.l - other.u, self.u - other.l)

    def __mul__(self, other):
        if type(other) is int:
            a, b = self.l * other, self.u * other
            return Interval(min(a, b), max(a, b))
        ends = (self.l * other.l, self.l * other.u,
                self.u * other.l, self.u * other.u)
        return Interval(min(ends) // S, -(-max(ends) // S))

    def inv(self):
        assert self.l * self.u > 0
        return Interval((S*S)//self.u, -((-S*S)//self.l))

    def mid(self):
        return Interval((self.l + self.u)//2)

    def sq(self):
        return self*self

    def mag(self):
        return F(max(abs(self.l), abs(self.u)), S)


def enclose(x):
    a = F(x) * S
    return Interval(a.numerator//a.denominator, -(-a.numerator//a.denominator))


def atan_recip(m):
    terms = [F((-1)**j, (2*j+1)*m**(2*j+1)) for j in range(33)]
    x, y = sum(terms[:32]), terms[-1]
    return Interval(enclose(x).l, enclose(x+y).u)


# Machin's formula. Both arctangents are enclosed by alternating sums.
PI = atan_recip(5)*16 - atan_recip(239)*4
ZERO, ONE = Interval(0), Interval(S)
assert 3*S < PI.l <= PI.u and PI.u**2 < 10*S**2
DEG = 36
assert 8**(2*DEG) * S < factorial(2*DEG)
COS = [enclose(F(1, (2*j-1)*(2*j))) for j in range(1, DEG)]
SINC = [enclose(F(1, (2*j)*(2*j+1))) for j in range(1, DEG)]


def series(x, coeff):
    """Enclose cos(x) or sin(x)/x by Horner and a Taylor remainder."""
    assert -8*S <= x.l and x.u <= 8*S
    y = x*x
    h = ONE
    for c in reversed(coeff):
        h = ONE - h*y*c
    return h + Interval(-1, 1)


def A(t, m):
    """Enclose sinc(t/m)^P."""
    assert P == 32
    return series(t*enclose(F(1, m)), SINC).sq().sq().sq().sq().sq()


def kernel(q, n, k):
    """q is the offset from k*pi, strictly between 0 and pi."""
    assert 0 < q.l <= q.u < PI.l
    c, s = series(q, COS), q*series(q, SINC)
    assert s.l > 0
    t = q + PI*k
    a, u, v = t.inv(), (q + PI*(k-n)).inv(), (q + PI*(k+n)).inv()
    cotq = c*s.inv()
    value = cotq + a - u - v
    negder = s.inv().sq() + a.sq() - u.sq() - v.sq()
    assert negder.l > 0
    b = (ONE - c*((-1)**(k+n)))*(s.sq()*negder).inv()
    return value, negder, b


def cert_roots(n):
    """Verify signs bracketing one root in every predicted cell."""
    cells = [k for k in range(K) if k != n-1 and not (n == k == 0)]
    estimates = list(nodes(n, K))
    assert len(cells) == len(estimates)
    for k, (guess, _) in zip(cells, estimates):
        q = (enclose(guess) - PI*k).mid()
        # Newton gives a better guess. Only the following sign test matters.
        for _ in range(2):
            value, negder, _ = kernel(q, n, k)
            q = (q + value*negder.inv()).mid()
        center = q
        assert center.l == center.u
        radius = S//10**27
        lo, hi = center.l - radius, center.u + radius
        assert kernel(Interval(lo), n, k)[0].l > 0
        assert kernel(Interval(hi), n, k)[0].u < 0
        q = Interval(lo, hi)
        b = kernel(q, n, k)[2]
        assert 0 < b.l and b.u < 5*S
        yield q + PI*k, b


def envelope(m):
    """All-grid, all-node, omitted-grid and omitted-node upper bounds."""
    M = (m+2)//3
    assert K > M
    total = M + F(M, P-1)
    leading = F(m, 3)**P/(P-1)
    return (1 + 2*total, 10*(1+total),
            2*leading/K**(P-1), 10*leading/(K-1)**(P-1))


def grid(m):
    return [A(PI*k, m)*(2 if k else 1) for k in range(K+1)]


def verify_one(table):
    a, c = 28, 40
    assert F(P, a) + F(P, c) < 2
    v, w = grid(a), grid(c)
    lhs = sum((x*y*2 for k, x in enumerate(v)
               for n, y in enumerate(w) if (k+n) % 2), ZERO)
    off = sum((w[n]*b*A(t, a)*2 for n, row in enumerate(table)
               for t, b in row), ZERO)
    rhs = sum(w[1::2], ZERO) + enclose(F(3, 2)) + off
    L, B, T, U = envelope(a)
    l, _, r, _ = envelope(c)
    tail = 2*(T*l + L*r) + r + U*l + B*r
    diff = lhs-rhs
    assert diff.mag() <= tail
    assert diff.mag()+tail < F(1, 10**12)
    print("PASS (3) interval residual including omitted tails < 1e-12")


def verify_six(table):
    m = 49
    assert 3*P < 2*m
    v = grid(m)
    # Density at zero of a sum of P uniform [-1/m,1/m] variables.
    num = sum((-1)**j * comb(P, j)*(P//2-j)**(P-1)
              for j in range(P//2+1))
    f0 = F(m*num, 2*factorial(P-1))
    lhs = enclose(8*f0**3)
    # Unordered distinct triples give 6 permutations with weight 4/3 each.
    distinct = sum((v[i]*v[j]*v[k]*8
                    for i, j, k in combinations(range(K+1), 3)
                    if not (i % 2 == j % 2 == k % 2)), ZERO)
    correction = sum((v[n]*b*A(t, m).sq()*8
                      for n, row in enumerate(table) for t, b in row), ZERO)
    rhs = distinct + ONE*6 + correction
    L, B, T, U = envelope(m)
    tail = 4*T*L*L + 4*(U*L + B*T)
    diff = lhs-rhs
    assert diff.mag() <= tail
    assert diff.mag()+tail < F(1, 10**12)
    print("PASS (6) interval residual including omitted tails < 1e-12")


def main():
    table = [list(cert_roots(n)) for n in range(K+1)]
    print(f"PASS {sum(map(len, table))} positive root brackets and weights")
    verify_one(table)
    verify_six(table)
    print("Interval checks concern two tests only, with the paper's node bounds.")


if __name__ == "__main__":
    main()
