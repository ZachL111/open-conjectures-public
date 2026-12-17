"""Finite arithmetic checks for the Erdős 536 lower bound.

Run with Python 3.10+ and no third-party packages. These exercises are
independent of the analytic estimates, which require the written proof.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import comb, factorial, isqrt, lcm, prod


def walks(k, h=0, path=()):
    """Yield vectors of occupancies whose path never drops below zero."""
    if len(path) == k:
        yield path, h
        return
    for b in range(h + 2):
        yield from walks(k, h + 1 - b, path + (b,))


def weight(b):
    return Fraction(1, prod(map(factorial, b)))


def check_walks():
    # Probabilities are multiplied by e^k to keep the calculation rational.
    for k in range(11):
        totals = Counter()
        for a, h in walks(k):
            totals[h] += weight(a)
        for h in range(k + 1):
            expected = Fraction(h + 1, k + 1) * Fraction(
                (k + 1) ** (k - h), factorial(k - h)
            )
            assert totals[h] == expected
    print("Nonnegative walk endpoint probabilities verified through k=10.")


def check_insertions():
    # Use the full input set of excursions and test r=1,2,3 even where
    # these exceed the value in the paper. The combinatorial inequality
    # used to bound the weight arriving at each b holds for every r.
    for k in range(4, 10):
        inputs = {a: weight(a) for a, h in walks(k) if h == 0}
        bins = range(k // 2, 3 * k // 4)  # zero-based
        m = len(bins)
        for r in (0, 1, 2, 3):
            arrivals = Counter()
            for a, w in inputs.items():
                for spots in product(bins, repeat=r):
                    b = list(a)
                    for i in spots:
                        b[i] += 1
                    arrivals[tuple(b)] += w / m**r
            assert sum(arrivals.values()) == sum(inputs.values())
            for b, w in arrivals.items():
                total = sum(b[i] for i in bins)
                upper = weight(b) * factorial(r) * comb(total, r) / m**r
                assert w <= upper
    print("Insertion mass and multiplicity inequalities verified through k=9.")


def prime_support(n):
    """Factor a squarefree n, returning None as soon as a square is found."""
    factors = []
    for d in range(2, isqrt(n) + 1):
        if n % d == 0:
            n //= d
            if n % d == 0:
                return None
            factors.append(d)
    if n > 1:
        factors.append(n)
    return factors


def separated(primes, equal_weight):
    bins = defaultdict(list)
    for mask in product((0, 1), repeat=len(primes)):
        d = prod(p for p, take in zip(primes, mask) if take)
        bins[sum(mask) if equal_weight else 0].append(d)
    for group in bins.values():
        ordered = sorted(group)
        if any(y < 2*x for x, y in zip(ordered, ordered[1:])):
            return False
    return True


def passes_sign_test(primes, equal_weight):
    for signs in product((-1, 0, 1), repeat=len(primes)):
        if not any(signs) or (equal_weight and sum(signs) != 0):
            continue
        x = prod(p for p, s in zip(primes, signs) if s == 1)
        y = prod(p for p, s in zip(primes, signs) if s == -1)
        if max(x, y) < 2*min(x, y):
            return False
    return True


def check_divisors():
    assert separated([2, 5, 11], True) and not separated([2, 5, 11], False)
    valid = {}
    for n in range(1, 4097):
        fac = prime_support(n)
        if fac is None:
            continue
        for mode in (False, True):
            assert separated(fac, mode) == passes_sign_test(fac, mode)
        if separated(fac, True):
            valid[n] = fac
    print("Signed relation tests verified for squarefree n through 4096.")

    # For each scale use the largest group of eligible elements of a
    # common weight. The asymptotic lower bound plays no role in this test.
    families = []
    for n in (8, 64, 4096):
        groups = defaultdict(list)
        for j, fac in valid.items():
            if n // 2 < j <= n and fac[-1] ** 2 > n:
                groups[len(fac)].append(j)
        families.append(max(groups.values(), key=len))
    edges = defaultdict(set)
    for a, b in combinations(sorted(sum(families, [])), 2):
        d = lcm(a, b)
        assert edges[a, d].isdisjoint(edges[b, d])
        edges[a, d].add(b)
        edges[b, d].add(a)
    print("No LCM triangle across scales 8, 64, 4096, block sizes",
          [len(block) for block in families])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so assertions are enabled.")
    check_walks()
    check_insertions()
    check_divisors()
