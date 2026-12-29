#!/usr/bin/env python3
"""Finite checks for the two-curve family. Run with Python 3.10 or later.

The assertions concern finite identities only. The final numerical comparison
uses a truncated Euler product and has no attached error estimate.
"""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd, isqrt, lcm, pi, prod, sqrt


def primes(bound):
    return [p for p in range(2, bound + 1)
            if all(p % d for d in range(2, isqrt(p) + 1))]


def trace_table(p):
    """Frobenius trace of y^2 = x^3 + ax + b, or None at singular models."""
    roots = Counter(y * y % p for y in range(p))
    counts = [roots[z] for z in range(p)]
    table = {}
    for a in range(p):
        rhs = [(x**3 + a*x) % p for x in range(p)]
        for b in range(p):
            if (4*a**3 + 27*b*b) % p == 0:
                table[a, b] = None
                continue
            t = p - sum(counts[(r + b) % p] for r in rhs)
            assert t*t <= 4*p
            if p <= 13:
                points = sum((y*y - x**3 - a*x - b) % p == 0
                             for x, y in product(range(p), repeat=2))
                assert t == p - points
            table[a, b] = t
    assert sum(t is None for t in table.values()) == p
    return table


def check_box(tables, ps, A, B):
    """Count ordered pairs, keeping both models nonsingular at every prime."""
    models = []
    for a, b in product(range(-A, A+1), range(-B, B+1)):
        vector = tuple(tables[p][a % p, b % p] for p in ps)
        if None not in vector:
            models.append(vector)
    assert 0 < len(models) < (2*A+1)*(2*B+1)
    direct = Counter(tuple(x+y for x, y in zip(u, v))
                     for u in models for v in models)
    hist = Counter(models)
    conv = Counter()
    for u, cu in hist.items():
        for v, cv in hist.items():
            conv[tuple(x+y for x, y in zip(u, v))] += cu*cv
    assert direct == conv
    assert sum(direct.values()) == len(models)**2
    return len(models), direct[(1,)*len(ps)]


def discrete_indices(p):
    """Label the elements of the small cyclic group F_p^* by powers."""
    for g in range(2, p):
        indices = {pow(g, j, p): j for j in range(p-1)}
        if len(indices) == p-1:
            return indices
    raise AssertionError("no generator")


def mobius(n):
    factors = [p for p in primes(n) if n % p == 0]
    return 0 if any(n % (p*p) == 0 for p in factors) else (-1)**len(factors)


def check_parseval(ps, A, B):
    """Compute the two sides independently using integer arithmetic.

    The multiplicative orbit calculation includes singular models with
    unit coefficients. Only the subsequent trace calculation drops them.
    """
    modulus = prod(ps)
    units = [u for u in range(modulus) if gcd(u, modulus) == 1]
    aa = [a % modulus for a in range(-A, A+1) if gcd(a, modulus) == 1]
    bb = [b % modulus for b in range(-B, B+1) if gcd(b, modulus) == 1]
    action = {(pow(u, 4, modulus), pow(u, 6, modulus)) for u in units}
    orbit = Counter(min((a*s % modulus, b*t % modulus) for s, t in action)
                    for a, b in product(aa, bb))
    size = prod(2*(p-1) for p in ps)
    assert size * len(action) == len(units)**2
    n = len(aa)*len(bb)
    left = size * sum(c*c for c in orbit.values()) - n*n

    # Sum over all nontrivial characters trivial on (u^4,u^6).
    indices = {p: discrete_indices(p) for p in ps}
    L = lcm(*(p-1 for p in ps))
    choices = [[(i, j) for i, j in product(range(p-1), repeat=2)
                if (4*i + 6*j) % (p-1) == 0] for p in ps]
    assert prod(map(len, choices)) == size

    # Raising the primitive L-th root to any coprime power permutes the
    # characters in our sum. Average over these powers. The sum of phases
    # at exponent k is the integer Ramanujan sum c_L(k).
    mu = {d: mobius(L//d) for d in range(1, L+1) if L % d == 0}
    ram = [sum(d*m for d, m in mu.items() if k % d == 0) for k in range(L)]
    right = 0
    for char in product(*choices):
        if not any(i or j for i, j in char):
            continue

        def phases(values, coord):
            return Counter(sum(ij[coord] * indices[p][v % p] * (L//(p-1))
                               for p, ij in zip(ps, char)) % L for v in values)

        fa, fb = phases(aa, 0), phases(bb, 1)
        counts = Counter()
        for i, ni in fa.items():
            for j, nj in fb.items():
                counts[(i+j) % L] += ni*nj
        right += sum(ni*nj*ram[(i-j) % L] for i, ni in counts.items()
                     for j, nj in counts.items())
    assert right == ram[0]*left
    return Fraction(left, n*n)


def local_factor(ell, target):
    """Level-one CJS factor, used below only for target 1."""
    assert target % ell != 0
    # For [[a,b],[c,t-a]] of determinant d, count b*c = a*(t-a)-d.
    total = 0
    for d in range(1, ell):
        h = [sum(2*ell-1 if (a*(t-a)-d) % ell == 0 else ell-1
                 for a in range(ell)) for t in range(ell)]
        assert sum(h) == ell*(ell**2-1)
        if ell <= 7:
            direct = Counter((a+e) % ell
                             for a, b, c, e in product(range(ell), repeat=4)
                             if (a*e-b*c) % ell == d)
            assert h == [direct[t] for t in range(ell)]
        total += sum(h[t]*h[(target-t) % ell] for t in range(ell))
    return Fraction(ell*total, (ell-1)*(ell*(ell**2-1))**2)


def compare(bound=127, cutoff=43):
    # Complete residue families conditioned on nonsingularity, target T=1.
    # Retain the finite sum of p^(-1/2) to separate prime-counting error.
    factor = prod(local_factor(ell, 1) for ell in primes(cutoff))
    actual = Fraction()
    scale = 0.0
    for p in primes(bound):
        if p < 5:
            continue
        hist = Counter(trace_table(p).values())
        del hist[None]
        hits = sum(m*hist[1-t] for t, m in hist.items())
        actual += Fraction(hits, (p*p-p)**2)
        scale += 1/sqrt(p)
    model = (8/(3*pi*pi))*float(factor)*scale
    print(f"Complete nonsingular families, T=1, 5 <= p <= {bound}")
    print(f"  Sum of exact local probabilities     {float(actual):.9f}")
    print(f"  CJS model truncated at ell <= {cutoff}    {model:.9f}")
    print("  This comparison is illustrative only.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so assertions are active.")
    small = {p: trace_table(p) for p in (5, 7, 11, 13)}
    for ps in [(5,), (7,), (11,), (13,), (5, 7), (7, 13)]:
        good, hits = check_box(small, ps, 7, 9)
        discrepancy = check_parseval(ps, 7, 9)
        print(f"m={prod(ps):2d}  good={good}  T=1 pairs={hits:5d}  "
              f"orbit chi-squared={discrepancy}")
    print("All finite identities passed for A=7, B=9.")
    compare()
