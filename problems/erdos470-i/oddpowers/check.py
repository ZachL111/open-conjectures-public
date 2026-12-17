"""Finite exact comparisons for Odd exponents and large prime supports."""

from fractions import Fraction as Q
from math import factorial, lcm, prod

if not __debug__:
    raise RuntimeError("Enable assertions")

A = Q(1932, 1000)
R = Q(20308, 10000)
LAM = Q(6487, 10000)
ALPHA = Q(5606, 10000)
KAPPA = Q(14, 10**6)


def negative_log_bound(z):
    """Upper bound on -log(1-z)."""
    assert 0 <= z < 1
    return sum(z**j / j for j in range(1, 13)) + z**13 / (13 * (1 - z))


def eta(t):
    return max((t - A) / t, (R - t) / (LAM * t))


def integral():
    assert 1 + LAM < sum(Q(1, 2**j * factorial(j)) for j in range(7))
    assert A - (R - A) / LAM > max(1, R / 2)
    n, unit = 2000, 10**12
    step = (R - A) / n
    total = 0
    for i in range(n):
        left, right = A + i * step, A + (i + 1) * step
        upper = max(eta(left), eta(right))
        assert upper < Q(1, 2)
        value = (ALPHA - 2 * negative_log_bound(max(2 - left, Q(0)))
                 - 2 * negative_log_bound(2 * upper))
        assert value > 0
        total += (value * step * unit) // right
    lower = Q(total, unit)
    target = negative_log_bound(1 - 2 / R)
    ceiling = -((-unit * target) // 1)
    assert lower > Q(15298, 10**6)
    assert target < Q(15283, 10**6)
    assert lower - target > Q(15, 10**6) > KAPPA
    print(f"Number of equal intervals {n}")
    print(f"Integral lower bound {total}/{unit}")
    print(f"log(r/2) upper bound {ceiling}/{unit}")
    print(f"Gap at least {total - ceiling}/{unit}")


def primes_of(n):
    p = 2
    while p * p <= n:
        if n % p == 0:
            yield p
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        yield n


def sieve_identities():
    checks = 0
    for m in range(2, 25, 2):
        for z in [2, 5, 10, 17, 31]:
            group = {d: list(primes_of(d)) for d in range(1, z + 1)}
            group = {d: ps for d, ps in group.items() if prod(ps) == d}

            def g(d):
                return Q(1, prod(p if m % p == 0 else p-1 for p in primes_of(d)))

            h = {d: prod((g(p)/(1-g(p)) for p in ps), start=Q(1))
                 for d, ps in group.items()}
            G = sum(h.values())
            weights = {}
            for d, ps in group.items():
                divisible = sum(v for j, v in h.items() if j % d == 0)
                weights[d] = (-1)**len(ps) * divisible / (G * g(d))
            assert weights[1] == 1 and max(map(abs, weights.values())) == 1
            assert sum(w*v*g(lcm(d, e)) for d, w in weights.items()
                       for e, v in weights.items()) == 1/G
            corrected = sum(
                Q(1, j)*prod(Q(p-1, p-2) for p in primes_of(j)
                             if p <= 7 and m % p != 0) for j in range(1, z + 1)
            )
            assert corrected <= G
            checks += 1
    print(f"Selberg weight examples {checks}")


if __name__ == "__main__":
    integral()
    sieve_identities()
