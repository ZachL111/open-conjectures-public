"""Finite exact tests of the sieve identities in 'A quantitative sieve
for squarefree returns'. Run with Python 3.10 or newer.

The code checks the two inequalities pointwise for each divisor cutoff,
then the identities and bounds after averaging over all zero-one vectors.
It does not certify the asymptotic estimates.
"""
from fractions import Fraction
from itertools import product
from math import prod


def check(primes, probabilities):
    n = len(primes)
    assert n == len(probabilities)
    assert all(0 <= 2*u <= 1 for u in probabilities)
    outcomes = list(product((0, 1), repeat=n))
    values = {v: prod(p for p, included in zip(primes, v) if included)
              for v in outcomes}
    ordered = sorted(outcomes, key=values.get)
    prob = {v: prod(u if included else 1-u
                    for u, included in zip(probabilities, v))
            for v in outcomes}
    zero = (0,)*n
    volume = prob[zero]
    assert sum(prob.values()) == 1
    # Each F_d is evaluated on every vector, including probability-zero
    # vectors. Incrementing the cutoff requires only one additional term.
    poly = {v: Fraction() for v in outcomes}
    rho = Fraction()
    for support in ordered:
        rho += prob[support]
        cutoff = values[support]
        norm = cost = tail = Fraction()
        for x in outcomes:
            poly[x] += prod((u-j) if on else (1-u)
                            for on, u, j in zip(support, probabilities, x))
            square = poly[x]**2
            assert (1-sum(x))*square <= int(x == zero) <= square/(rho**2)
            norm += prob[x]*square
            cost += prob[x]*sum(x)*square
            if values[x] > cutoff:
                tail += prob[x]*sum(x)
        assert poly[zero] == rho
        assert norm == volume*rho
        assert cost <= volume*tail
    assert poly == {x: int(x == zero) for x in outcomes}
    return len(outcomes)**2


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so assertions are enabled.")
    primes = (2, 3, 5, 7, 11, 13)
    tests = [
        [Fraction(1, 2)]*len(primes),
        [Fraction(i, 10) for i in range(len(primes))],
        [Fraction(2, p*p) for p in primes],
        [Fraction(1, p**3) for p in primes],
    ]
    count = sum(check(primes, u) for u in tests)
    print("Verified pointwise and expectation bounds over",
          count, "pairs of outcomes and cutoffs.")
