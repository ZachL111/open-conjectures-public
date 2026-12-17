"""Exact small checks for The excess of a primitive weird number.

Run with python3 -IB check.py.  This script uses no third-party packages.
It does not certify the asymptotic estimates in the proof.
"""
from bisect import bisect_right
from itertools import accumulate, combinations, permutations, product
from math import comb, prod

PRIMES = (2, 3, 5, 7, 11, 13, 17, 19)


def divisor_list(primes, exponents):
    values = [1]
    for p, exponent in zip(primes, exponents):
        values = sorted(x * p**j for x in values for j in range(exponent + 1))
    return values


def partial_sums():
    tested = gaps = 0
    for length in range(1, 7):
        for primes in combinations(PRIMES, length):
            for exponents in product((1, 2), repeat=length):
                values = divisor_list(primes, exponents)
                # Check the sharper rational bounds from the actual prefixes.
                numerator = denominator = ratio_num = ratio_den = 1
                prefix = sigma = 1
                for p, e in zip(primes, exponents):
                    if p * denominator > numerator * sigma:
                        numerator, denominator = p, sigma
                    if p * ratio_den > ratio_num * prefix:
                        ratio_num, ratio_den = p, prefix
                    sigma *= sum(p**j for j in range(e + 1))
                    prefix *= p**e
                assert prefix == values[-1] and sigma == sum(values)
                for x, y, earlier in zip(values, values[1:], accumulate(values)):
                    # Between successive divisors the left limit at y is worst.
                    assert earlier * numerator >= y * denominator
                    assert y * ratio_den <= x * ratio_num
                    gaps += 1
                tested += 1
    return tested, gaps


def cyclic_products():
    cases = tests = 0
    for length in range(2, 6):
        for exponents in product((1, 2, 3), repeat=length):
            primes = PRIMES[:length]
            divisors = divisor_list(primes, exponents)
            total = divisors[-1]
            paths = []
            for start in range(length):
                indices = tuple((start + j) % length for j in range(length))
                path = [1]
                for i in indices:
                    for _ in range(exponents[i]):
                        path.append(path[-1] * primes[i])
                assert path[-1] == total
                paths.append(path)
            # Between critical values each path has a fixed last product.
            for y in divisors:
                if not primes[-1] <= y < total:
                    continue
                seen = set()
                for start, path in enumerate(paths):
                    b = path[bisect_right(path, y) - 1]
                    assert b not in seen and b <= y < b * primes[-1]
                    seen.add(b)
                    starts = []
                    for i, p in enumerate(primes):
                        if b % p == 0 and b % (primes[i - 1]**exponents[i - 1]):
                            starts.append(i)
                    assert starts == [start]
                    tests += 1
            cases += 1
    return cases, tests


def stopping_products():
    cases = tests = 0
    for primes in ((11, 13, 17, 19), (7, 11, 13, 17, 19, 23),
                   (11, 13, 17, 19, 23, 29, 31)):
        p, cap = primes[0], primes[-1]
        k, whole = len(primes), prod(primes)
        assert cap < p * p
        divisors = divisor_list(primes, (1,) * k)
        paths = [list(accumulate(perm, lambda x, y: x * y))
                 for perm in permutations(primes)]
        for y in sorted({cap * cap, *divisors}):
            if not cap * cap <= y <= whole // (p * p):
                continue
            frequencies = {}
            for path in paths:
                j = bisect_right(path, y)
                assert 2 <= j <= k - 2
                b = path[j - 1]
                assert b <= y < cap * b
                frequencies[b] = 1 + frequencies.get(b, 0)
                tests += 1
            assert len(frequencies) >= comb(k, 2)
            assert max(frequencies.values()) * comb(k, 2) <= len(paths)
            cases += 1
        # Pair omissions in the next range, checked at its two endpoints.
        for a, b in combinations(primes, 2):
            layer = whole // (a * b)
            assert layer * p * p <= whole
            assert whole <= layer * cap * cap
    return cases, tests


def phase_test():
    tests = bad = 0
    for primes, exponents in [((3, 5), (5, 4)), ((2, 7, 13), (6, 3, 1)),
                              ((3, 5, 7, 11), (1, 3, 2, 1))]:
        values = divisor_list(primes, exponents)
        d = len(primes)
        assert all(y <= 2 * d * x for x, y in zip(values, values[1:]))
        for cap in (17, 123, 1021, 4097, values[-1]):
            assert cap <= values[-1]
            chain = [1]
            for b in values:
                if 2 * chain[-1] <= b <= cap:
                    chain.append(b)
            assert 4 * d * chain[-1] >= cap and sum(chain) <= 2 * cap
            assert all(2*x <= y <= 4*d*x for x, y in zip(chain, chain[1:]))
            # t = a/r in [0,1/2].  Compare exact squared errors after
            # clearing the denominator, including frequencies near 1/(3 cap).
            for r in (997, 1000, 12 * cap):
                for a in sorted({*range(min(501, r//2+1)), r//2}):
                    tests += 1
                    if 3 * cap * a < r:
                        continue
                    b = max(x for x in chain if 2 * x * a <= r)
                    assert 12 * d * b * a >= r
                    cost = sum(min(x*a % r, -x*a % r)**2 for x in chain)
                    assert 144 * d*d * cost >= r*r
                    bad += 1
    return tests, bad


def small_interval():
    # A two-coordinate analogue small enough for direct bitset enumeration.
    primes = ((3, 5), (7, 11))
    cap = 4 * 11**3
    weights = []
    for choices in product(*primes):
        x = prod(choices)
        while x <= cap:
            weights.append(x)
            x *= 2
    assert len(weights) == len(set(weights))
    sums = 1
    for w in weights:
        sums |= sums << w
    total = sum(weights)
    first = (total - cap + 1) // 2
    span = cap + 1
    target = (1 << span) - 1
    assert (sums >> first) & target == target
    return len(weights), first, first + cap


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions must be enabled')
    print('Prefixes and adjacent pairs:', *partial_sums())
    print('Repeated-power lists and cyclic starts:', *cyclic_products())
    print('Cutoffs and permutation paths:', *stopping_products())
    print('Chain phases and bad phases:', *phase_test())
    print('Two-coordinate weight count and interval endpoints:', *small_interval())
