#!/usr/bin/env python3
"""Independent checks for the high-cusp random wave calculation.

Run with Python 3, NumPy and SciPy. No data files or network are used.
The determinant and Hecke tests use rational arithmetic. The integral tests
check model formulas numerically. They do not evaluate actual Maass forms,
establish uniform error estimates, or prove a limiting distribution.
"""

from fractions import Fraction as Q
from itertools import combinations
from math import acosh, cos, hypot, log, pi, prod, sin
from random import Random

import numpy as np
from scipy.integrate import quad
from scipy.special import j0


def check(condition, message):
    if not condition:
        raise AssertionError(message)


def determinant(rows):
    """Gaussian elimination over the rationals, with row interchanges."""
    a = [row[:] for row in rows]
    value = Q(1)
    for j in range(len(a)):
        pivot = next((k for k in range(j, len(a)) if a[k][j]), None)
        if pivot is None:
            return Q(0)
        if pivot != j:
            a[j], a[pivot] = a[pivot], a[j]
            value *= -1
        value *= a[j][j]
        for k in range(j + 1, len(a)):
            c = a[k][j] / a[j][j]
            for i in range(j + 1, len(a)):
                a[k][i] -= c * a[j][i]
    return value


def phase_test():
    # H(z) = acosh(1/z) - sqrt(1-z^2), z = n*s/N, D = s*d/ds.
    # Write h = sqrt(1-z^2). Start with D H = -h and differentiate
    # Laurent monomials by D h^e = e(h^e - h^(e-2)).
    # Divide each column by h to make the entire test rational.
    rng = Random(11037)
    count = 0
    for m in range(1, 9):
        for trial in range(12):
            s = Q(13 + trial, 13)
            N = 10007 if trial % 2 else 113
            top = int((N - 1) / s)
            ns = (rng.sample(range(1, top + 1), m) if trial % 3
                  else list(range(top - m + 1, top + 1)))
            h2 = [1 - (s * n / N) ** 2 for n in ns]
            x = [1 / b - 1 for b in h2]
            vandermonde = prod(b - a for a, b in combinations(x, 2))
            # Leading coefficient of the normalized row of order k+1
            # in x = z^2/(1-z^2) is -prod_{j=0}^{k-1}(2j-1).
            expected = vandermonde * prod(
                -prod(2 * j - 1 for j in range(k)) for k in range(m))
            for ordinary in (False, True):
                # Also test s^k d^k/ds^k = D(D-1)...(D-k+1).
                terms = {1: -1}
                rows = []
                for k in range(1, m + 1):
                    rows.append([sum(c * b ** ((e - 1) // 2)
                                     for e, c in terms.items()) for b in h2])
                    nxt = {}
                    for e, c in terms.items():
                        nxt[e] = nxt.get(e, 0) + (e - ordinary * k) * c
                        nxt[e - 2] = nxt.get(e - 2, 0) - e * c
                    terms = nxt
                check(determinant(rows) == expected != 0,
                      f"phase determinant failed at {m=}, {s=}, {ordinary=}")
                count += 1
    print(f"Phase derivatives     {count} exact determinant checks passed")


def hecke_test():
    # lambda(p^a)^4 = sum_j c(a,j) lambda(p^(2j)).
    # Evaluate the prime-power recurrence independently of the pair count.
    count = 0
    for t in (Q(0), Q(-2), Q(1, 3), Q(-7, 5), Q(2), Q(9, 4)):
        values = [Q(1), t]
        for _ in range(47):
            values.append(t * values[-1] - values[-2])
        for a in range(13):
            coeffs = [sum(abs(i - k) <= j <= i + k
                          for i in range(a + 1) for k in range(a + 1))
                      for j in range(2 * a + 1)]
            check(coeffs[0] == a + 1, "wrong constant Hecke coefficient")
            check(sum(c * values[2 * j] for j, c in enumerate(coeffs))
                  == values[a] ** 4, f"Hecke expansion failed at {a=}, {t=}")
            count += 1
    print(f"Hecke fourth powers   {count} exact evaluations passed")


def angular_test():
    # The horizontal and vertical frequencies are sin(theta), cos(theta).
    # Average the two horizontal factors first for a random center.
    # At a reflection line keep their product, including the parity.
    worst = 0.0
    count = 0
    for u, v, U, V in [(0, 0, 0, 0), (1.25, -0.4, -2, 0.2),
                       (-3, 4, 2, -1), (0, 2, -1, 2), (15, 7, -2, 3)]:
        for parity in (0, 1, -1):
            def integrand(theta):
                a = sin(theta)
                if parity == 0:
                    horizontal = cos((u - U) * a) / 2
                elif parity == 1:
                    horizontal = cos(u * a) * cos(U * a)
                else:
                    horizontal = sin(u * a) * sin(U * a)
                return 4 / pi * horizontal * cos((v - V) * cos(theta))

            actual = quad(integrand, 0, pi / 2, epsabs=1e-12, epsrel=1e-12)[0]
            target = j0(hypot(u - U, v - V)) + parity * j0(hypot(u + U, v - V))
            worst = max(worst, abs(actual - target))
            count += 1
    check(worst < 1e-11, "angular covariance mismatch")
    print(f"Angular covariance    {count} cases, maximum error {worst:.2e}")


def wkb_integral(t, r):
    # One standing mode with weight mu=1, horizontal factor 1, and
    # height density 1. Integrate its fourth power over
    # 1 <= s <= (1-t^(-2/3))/r. With r*s=sech(h), the exact phase
    # H(r*s)=h-tanh(h) and ds/(1-(r*s)^2)=-dh/(r*sinh(h)).
    # This uses the oscillation itself, not a pre-averaged sin^4.
    lo = acosh(1 / (1 - t ** (-2 / 3)))
    hi = acosh(1 / r)
    cells = int(np.ceil((hi - lo) * t))
    step = (hi - lo) / cells
    nodes, weights = np.polynomial.legendre.leggauss(12)
    result = 0.0
    for start in range(0, cells, 4096):
        indices = np.arange(start, min(start + 4096, cells))[:, None]
        h = lo + step * (indices + (1 + nodes) / 2)
        s = 1 / (r * np.cosh(h))
        phase = t * (h - np.tanh(h)) + pi / 4
        amplitude = 2 * np.sqrt(2 * s / pi)
        result += np.sum(weights * (amplitude * np.sin(phase)) ** 4
                         / (r * np.sinh(h))) * step / 2
    return result


def fourth_test():
    r = 2 / 3
    t1, t2 = 25000, 100000
    slope = r ** 3 * (wkb_integral(t2, r) - wkb_integral(t1, r)) / log(t2 / t1)
    horizontal = quad(lambda x: cos(2 * pi * x) ** 4, 0, 1)[0]
    for label, observed, expected in [
            ("axis", slope, 8 / pi ** 2),
            ("uniform x", slope * horizontal, 3 / pi ** 2)]:
        error = abs(observed / expected - 1)
        check(error < 0.003, f"unexpected logarithmic coefficient for {label}")
        print(f"Fourth, {label:9}     slope {observed:.6f}, target {expected:.6f},"
              f" relative error {error:.2e}")


if __name__ == "__main__":
    phase_test()
    hecke_test()
    angular_test()
    fourth_test()
    print("All finite checks passed. No spectral limit was tested.")
