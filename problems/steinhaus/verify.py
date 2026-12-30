"""Finite exact-arithmetic checks for The measurable planar Steinhaus problem.

Use Python 3.9 or newer. These examples do not establish any limiting estimate.
"""
from fractions import Fraction as Q
from itertools import product
from math import comb, gcd


def verify_exponents():
    p0 = Q("2.95")
    lam = Q(".369")
    tau = list(map(Q, (".15", ".236", ".278", ".311")))
    errors = list(map(Q, ("1.8", ".425", ".385", ".328")))
    assert Q(131, 208) < Q(".63") < 1 - lam
    assert Q(".98") * lam > Q(".36")
    assert Q(".35") * p0 > 1
    assert p0 < 3
    assert -Q(".999") + 2 * Q(".48") < 0
    assert -Q(".999") + Q(".075") * p0 + Q(".48") * (2 - p0 / 6) < 0
    assert Q(".15") / Q(".48") < Q(".328")
    assert tau[1] / Q(".328") > Q(".48")
    assert Q(".664") == (1 + Q(".328")) / 2
    assert Q(1, 3) + Q(".001") < 1 - Q(".664")
    assert Q(".0001") < Q(".48") * Q(".001")
    assert 1 - (2 + tau[-1]) / 8 > Q(".001")
    print("Local squared-norm estimates")
    for i in (1, 2, 3):
        decay = 1 - tau[i] / Q(".328") + tau[i - 1]
        assert decay > errors[i]
        assert errors[i] < errors[i - 1]
        print(f"  stage {i}   available {decay}   used {errors[i]}")
    # For positive alpha the first candidate exceeds alpha by its slope.
    # Every other difference decreases, so the upper endpoint suffices.
    slopes = [Q(".99") * lam * p0, Q(".99") * lam]
    slopes += [(2 + t) * lam for t in tau]
    constants = [Q(0), *errors, tau[-1]]
    endpoint = Q("2.01")
    assert slopes[0] > 1 and all(s < 1 for s in slopes[1:])
    print("Refinement margins at alpha = 201/100")
    for index, (s, c) in enumerate(zip(slopes, constants)):
        delta = c + endpoint * (s - 1)
        assert delta > 0
        print(f"  candidate {index + 1}   {delta}")


def verify_geometry():
    count = 0
    points = list(product(range(-2, 3), repeat=2))
    for y, z, x in product(points, repeat=3):
        dx, dy = y[0] - z[0], y[1] - z[1]
        if dx == dy == 0:
            continue
        w2 = dx * dx + dy * dy
        ax, ay = y[0] - x[0], y[1] - x[1]
        bx, by = z[0] - x[0], z[1] - x[1]
        n, m = ax * ax + ay * ay, bx * bx + by * by
        ell = n - m
        v2 = Q((dx * ay - dy * ax) ** 2, w2)
        assert n == v2 + Q((ell + w2) ** 2, 4 * w2)
        # Squared Jacobian and the two directional projections.
        assert (4 * (ax * by - bx * ay)) ** 2 == 16 * w2 * v2
        assert 2 * (ax * dx + ay * dy) == ell + w2
        assert 2 * (bx * dx + by * dy) == ell - w2
        # The line arithmetic uses u/w = G'(ell_0).
        r2, s2 = sum(i * i for i in y), sum(i * i for i in z)
        ell0 = r2 - s2
        alpha0 = Q(ell0 + w2, 2 * w2)
        d2 = Q((dx * y[1] - dy * y[0]) ** 2, w2)
        assert r2 - alpha0 * ell0 == d2 + alpha0 * (1 - alpha0) * w2
        count += 1
    print(f"Circle identities checked on {count} ordered triples")


def verify_sieve():
    # Test the lower and upper polynomials in the block sieve.
    def partial(k, degree):
        return sum((-1) ** i * comb(k, i) for i in range(degree + 1))

    cases = 0
    for hits in product(range(9), repeat=3):
        up = [partial(k, 2 * j + 2) for j, k in enumerate(hits)]
        low = [partial(k, 2 * j + 3) for j, k in enumerate(hits)]
        base = up[0] * up[1] * up[2]
        lower = base - sum((up[i] - low[i]) * up[i - 1] * up[i - 2]
                           for i in range(3))
        assert lower <= int(not any(hits)) <= base
        cases += 1
    print(f"Block sieve inequalities checked on {cases} triples")

    primes = (2, 3, 5, 7, 11, 13, 17, 19)
    cases = 0
    for a, q in product(range(-9, 10), range(1, 10)):
        if not a * (a - q) or gcd(a, q) != 1:
            continue
        for n, m in product(range(1, 10), repeat=2):
            h = q * n - a * (n - m)
            if h == 0:
                continue
            for prime in primes:
                bad = sum((n + t * a) * (m + t * (a - q)) % prime == 0
                          for t in range(prime))
                slope_bad = a * (a - q) % prime == 0
                determinant_bad = h % prime == 0
                if slope_bad and determinant_bad:
                    assert bad == prime
                elif slope_bad or determinant_bad:
                    assert bad == 1
                    assert Q(prime, prime - 1) <= 1 + Q(2, prime)
                else:
                    assert bad == 2
                cases += 1
    print(f"Affine sieve residue counts checked on {cases} examples")


def verify_rectangular():
    cases = 0
    for a, b in product(range(1, 12), repeat=2):
        if gcd(a, b) != 1:
            continue
        for prime in (2, 3, 5, 7, 11, 13, 17, 19):
            bad = sum((a * x * x + b * y * y) % prime == 0
                      for x, y in product(range(prime), repeat=2))
            if 2 * a * b % prime == 0:
                assert bad == prime
            elif pow(-a * b, (prime - 1) // 2, prime) == 1:
                assert bad == 2 * prime - 1
            else:
                assert bad == 1
            cases += 1
    print(f"Rectangular sieve residue counts checked on {cases} examples")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without python -O so that assertions are active.")
    verify_exponents()
    verify_geometry()
    verify_sieve()
    verify_rectangular()
