#!/usr/bin/env python3
"""Exact finite checks for 'Shifted primes and the excess of a weird number'.

Use Python 3.11+ with assertions enabled. The asymptotic estimates are
proved on paper. Nothing in this script estimates a cutoff for the theorem.
"""

from collections import Counter
from fractions import Fraction as F
from math import gcd, prod


def constants():
    a = F(11, 20)
    r = F(3, 19)
    assert 2 * (r + r**3 / 3) > F(7, 22)
    # M/c and V/c^2 for the capped first and second moments
    M = 1 + F(7, 22)
    V = F(1, 2) + F(7, 22)
    assert ((F(1, 2) - a / 11) ** 2 == a * (1 - a) * V)
    assert a * M - (F(1, 2) - a / 11) == F(11, 40)
    assert a - F(11, 40) * F(2, 11) == F(1, 2)
    for m, lower in [(2, 147488), (4, 217527)]:
        assert F(lower, 100000) ** 5000 < m**2803 < F(lower + 1, 100000) ** 5000
    assert (F(217527, 100000) - 2) / 4 > F(438, 10000)
    assert F(147224, 100000) ** 50000 < 2**27901 < F(147225, 100000) ** 50000
    print("Rational comparisons for the second moment and coefficients passed")


def factor(n):
    result = {}
    p = 2
    while p * p <= n:
        if n % p == 0:
            result[p] = 0
            while n % p == 0:
                result[p] += 1
                n //= p
        p += 1
    if n > 1:
        result[n] = 1
    return result


def divisors(n):
    ds = [1]
    for p, e in factor(n).items():
        ds = [d * p**j for d in ds for j in range(e + 1)]
    return sorted(ds)


def attainable(ds):
    bits = 1
    for d in ds:
        bits |= bits << d
    return bits


def covers(bits, total, radius):
    length = total - 2 * radius + 1
    assert length > 0
    return ((bits >> radius) & ((1 << length) - 1)).bit_count() == length


def interval_tests(counts):
    for w in range(3, 5001, 2):
        ds = divisors(w)
        R = sum(ds) - w
        if R * 10 < 9 * w:
            continue
        bits = attainable(ds[:-1])
        missing = ~bits & ((1 << (R // 2 + 1)) - 1)
        B = max(1, missing.bit_length())
        if 2 * B > R or 5 * B > w:
            continue
        assert covers(bits, R, B)
        counts["initial intervals"] += 1
        # For real s the lower bound decreases between integral jumps.
        for s in range(3, w // (2 * B) + 1):
            k = (w - 1) // s
            assert B <= k <= R - B and bits >> k & 1
            # w*T_w(s), computed directly with the complementary divisors
            mass = sum(w // d for d in ds if d > s)
            assert mass == sum(d for d in ds if d * s < w)
            assert mass >= k and (mass + 1) * s >= w
            counts["tail inequalities"] += 1
        for q in (3, 5, 7, 11, 13, 17, 19):
            if w % q == 0 or 2 * B * q > w:
                continue
            for exponent in (1, 2):
                new = divisors(w * q**exponent)[:-1]
                assert covers(attainable(new), sum(new), B)
                counts["full-power insertions"] += 1


def cost_tests(counts):
    primes = [p for p in range(3, 62) if factor(p) == {p: 1}]
    for w in range(3, 10001, 2):
        fs = factor(w)
        S = sum(divisors(w))
        P = min(fs)
        U = sorted(set(primes) | set(fs))
        # Include all possible marked primes through 61, and every prime of w.
        marked = {q for q in primes if q >= P and any(
            p > P and (q + 1) % p == 0 and S % p != 0 for p in fs)}
        for q in marked:
            assert fs.get(q, 0) % 2 == 0
            if q in fs:
                counts["marked present primes"] += 1
            else:
                counts["marked absent primes"] += 1
        assert gcd(w, S) == gcd(w, S - 2 * w)
        for m in (2, 4, 7):
            # Exact multiplicative form of (8) for X = 61, Y = 100.
            # The finite sum omits terms outside U, all of which
            # correspond to absent primes and only weaken the bound.
            small = sum(q <= 61 and a < m and a % 2 == 0 for q, a in fs.items())
            left = w * 61 ** ((m - 2) * small)
            middle = prod(q ** (m if q in marked else 1) for q in fs)
            right = F(S, w) ** 100
            for q in U:
                if q >= P:
                    cap = F(q, q - 1) ** 100 / q ** (m if q in marked else 1)
                    right /= max(1, cap)
            assert left >= middle >= right
            counts["prime-cost inequalities"] += 1


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use Python with assertions enabled.")
    constants()
    counts = Counter()
    interval_tests(counts)
    cost_tests(counts)
    for key, value in sorted(counts.items()):
        assert value > 0
        print(f"{key} = {value}")
    print("All finite tests passed.")
