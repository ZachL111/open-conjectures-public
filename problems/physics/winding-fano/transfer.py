#!/usr/bin/env python3
"""Independent, exact checks of the winding bounds. Run with Python 3.8+.

Uses only the standard library. This is a finite search for counterexamples.
Each pair (u[i], w[i]) gives the rates on edge i -> i+1 and its reverse.
The signed count increases by one per forward turn. Away from equilibrium
the orientation is chosen to make the mean current positive.
"""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import prod
from random import Random


def trace_coefficients(u, w):
    """Return coefficients through s^3 of the trace of T_(N-1) ... T_0.

    Lift the backward eigenvector to the line with f[i+N] = exp(z) f[i].
    Then T_i maps (f[i], f[i-1]) to u[i] (f[i+1], f[i]), where
    T_i has rows (s + u[i] + w[i-1], -w[i-1]) and (u[i], 0).
    The product has determinant U W and eigenvalue U exp(z) at s = lambda(z).
    Hence its trace at that s is U exp(z) + W exp(-z), with U = prod(u)
    and W = prod(w). Terms of order four or higher cannot affect the tests.
    """
    a, b, c, d = [1, 0, 0, 0], [0] * 4, [0] * 4, [1, 0, 0, 0]
    for i, p in enumerate(u):
        q = w[i - 1]
        # Left multiply by T_i, truncating each polynomial modulo s^4.
        a, b, c, d = (
            [(p + q) * a[k] - q * c[k] + (a[k - 1] if k else 0) for k in range(4)],
            [(p + q) * b[k] - q * d[k] + (b[k - 1] if k else 0) for k in range(4)],
            [p * x for x in a],
            [p * x for x in b],
        )
    return tuple(x + y for x, y in zip(a, d))


def check(u, w):
    """Test one ring and return the applicable branch of the bound."""
    n = len(u)
    U, W = prod(u), prod(w)
    q0, q1, q2, q3 = trace_coefficients(u, w)
    if q0 != U + W or q1 <= 0:
        raise AssertionError(("trace", u, w, q0, q1))

    # Differentiate the trace identity at z = 0. At equilibrium test C4/C2.
    delta = abs(U - W)
    if delta == 0:
        ratio = 1 - Fraction(6 * q2 * q0, q1**2)
        if n**2 * ratio < 1 or ratio >= 1:
            raise AssertionError(("equilibrium", u, w, ratio))
        return "equilibrium"

    F = Fraction(q0, delta) - Fraction(2 * q2 * delta, q1**2)
    S = 1 - Fraction(6 * q2 * delta, q1**2) * F - Fraction(6 * q3 * delta**2, q1**3)
    if n * F <= 1 or S >= 1:
        raise AssertionError(("range", u, w, F, S))

    # Use the strongest applicable cap v = F. If F >= p_* = N/(4(N-1)),
    # the floor is the unconstrained g_N.
    if 4 * (n - 1) * F >= n:
        if 16 * (n - 1)**2 * S <= 8 * (n - 1) - n**2:
            raise AssertionError(("unconstrained", u, w, F, S))
        return "unconstrained"

    # For r = N F - 1, N^2 f_N(F) = 1 + 3r^2 - 2(N-2) sqrt(r^3/(N-1)).
    # The strict lower bound holds immediately for negative excess.
    # Only square when both sides of the comparison are nonnegative.
    r = n * F - 1
    excess = 1 + 3 * r**2 - n**2 * S
    if excess >= 0 and (n - 1) * excess**2 >= 4 * (n - 2)**2 * r**3:
        raise AssertionError(("constrained", u, w, F, S))
    return "constrained"


def grid():
    """Every labelled assignment of two possible rates to 2N directions."""
    for n in range(3, 9):
        for rates in product((1, 10), repeat=2 * n):
            yield rates[:n], rates[n:]


def stress():
    """Reproducible biased, large-integer, and near-equilibrium inputs."""
    rng = Random(617)
    scale = 10**10
    for n in (8, 9, 10, 15, 32, 50):
        for _ in range(250):
            u = [rng.randint(1, 200) for _ in range(n)]
            w = [rng.randint(1, 30) for _ in range(n)]
            yield u, w

            u = [rng.randint(1, scale**2) for _ in range(n)]
            w = [rng.randint(1, scale**2) for _ in range(n)]
            yield u, w

            # Rotating preserves the product. Perturb one rate by one unit.
            u = [scale * rng.randint(1, 100) for _ in range(n)]
            w = u[1:] + u[:1]
            w[-1] += 1
            yield u, w


def report(label, counts):
    print(f"{label}: {sum(counts.values()):,} passed "
          f"({counts['constrained']:,} constrained, "
          f"{counts['unconstrained']:,} unconstrained, "
          f"{counts['equilibrium']:,} equilibrium)")


if __name__ == "__main__":
    grid_counts = Counter(check(u, w) for u, w in grid())
    report("Grid", grid_counts)
    stress_counts = Counter(check(u, w) for u, w in stress())
    report("Stress", stress_counts)
    report("Total", grid_counts + stress_counts)
