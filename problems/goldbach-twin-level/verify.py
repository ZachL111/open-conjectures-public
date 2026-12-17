"""Exact arithmetic checks for Goldbach and twin-prime alternatives.

Checks finite identities and arithmetic in the draft. The calls to the
linear sieve, the prime number theorem and Markov's inequality are analytic.
"""
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement
from math import comb, prod


def log_bounds(x):
    """Enclose log(x) by the atanh series after binary range reduction."""
    x = Q(x)
    assert x >= 1
    k = 0
    while x > 2:
        k += 1
        x /= 2

    def series(t):
        z = (t - 1) / (t + 1)
        lo = 2 * sum(z**j / j for j in range(1, 64, 2))
        return lo, lo + 2 * z**65 / (65 * (1 - z*z))

    a, b = series(x)
    c, d = series(Q(2))
    return a + k*c, b + k*d


def constants():
    # H_n - log(n+1) increases to Euler's constant.
    gamma_low = sum(Q(1, j) for j in range(1, 1001)) - log_bounds(1001)[1]
    assert gamma_low > log_bounds(1/Q(".562"))[1]
    cap = Q(".565")
    assert Q(".562") + Q(2, 6*120) < cap
    a = Q(".30")
    assert 1 - 2*Q(1, 4) > 6*a*Q(1, 4)
    assert cap * (1 + a/2) < Q(".650")
    assert (1-3*a)**2/(4*a*a) == Q(1, 36)
    tail = cap/a * ((1-a)**2/2 + (1-2*a)**3/(6*a) + (1-3*a)**2/72)
    assert tail < Q(".529")
    print("Upper-sieve loss < .650 delta. Completion loss =", tail, "times delta or less.")
    B = Q("1.49")
    assert B + a == Q("1.79")
    assert (B+a)/4 < Q(1, 2)
    gap = 4*B - 2 - Q(".650") - Q(".529") - 4*log_bounds(2)[1]
    assert gap > Q(".008")
    print("Positive lower bound coefficient exceeds", int(gap*10**6), "millionths.")
    u = (B + a)/1000
    assert u/(1-u) < Q(".0018")
    print("At level .999 the limiting exponent ratio is at most", u/(1-u))
    level = Q(".999")
    selberg = Q("2.379") + 2/level + 4*log_bounds(level/(level - Q(".0003")))[1]
    assert selberg < Q("4.39")
    print("At level .999 the Selberg deviation bound is below .00439 before o(1).")
    # Use pi < 22/7, by the classical positive-integral proof.
    assert (2*Q(22, 7))**2 < 41*(1-Q(1, 123))**2
    assert 1 - 6*Q(1, 10) - 9*Q(1, 10)**2 > 0
    print("Chebyshev and Markov constant comparisons passed.")


def subset_sum(values, level):
    def weight(u):
        return (1-u)*(level-u)

    return sum((-1)**len(D) * weight(sum(D))
               for k in range(len(values)+1)
               for D in combinations(values, k))


def divisor_identity():
    count = 0
    for k in range(1, 9):
        for block in combinations_with_replacement(range(1, 6), k):
            # Test at two different completions of the same simplex.
            for total in (Q(4, 5), Q(997, 1000)):
                level = Q(4, 5)
                values = tuple(total*j/sum(block) for j in block)
                if k == 1:
                    expected = level - (1-total)*(level-total)
                elif k == 2:
                    expected = 2*prod(values)
                else:
                    expected = 0
                assert subset_sum(values, level) == expected
                count += 1
    print("Quadratic divisor identities checked:", count)


def local_factors():
    # Check the baseline normalizations at every prime through 2000.
    ok = 0
    for p in range(2, 2001):
        if any(p % k == 0 for k in range(2, int(p**.5)+1)):
            continue
        assert Q(p, p-1)*(1-Q(1, p)) == 1  # p divides h
        if p != 2:
            s = 1 - Q(1, (p-1)**2)
            assert s*(1+Q(1, p*(p-2))) == 1
            assert s*Q(p-1, p-2) == Q(p, p-1)
            for k in (1, 2, 3):
                assert s*Q(p-1, p-2)/p**k == Q(1, p**(k-1)*(p-1))
        ok += 1
    print("Euler factors checked at", ok, "primes.")


def newton():
    # Illustrate the bounded Newton expansion with T_6(1-(1-sqrt(3)/2)k).
    # Exact arithmetic in Q[sqrt(3)] via conjugate coefficient pairs.
    def mul(x, y):
        a, b = x
        c, d = y
        return a*c+3*b*d, a*d+b*c

    def add(x, y):
        return x[0]+y[0], x[1]+y[1]

    def scale(x, v):
        return v*x[0], v*x[1]

    def positive(x):
        a, b = x
        if b >= 0:
            return a >= 0 or 3*b*b >= a*a
        return a >= 0 and a*a >= 3*b*b

    def bounded(x, v):
        return positive(add((v, 0), x)) and positive(add((v, 0), scale(x, -1)))

    def cheb(k):
        z = (1-k, Q(k, 2))
        v, w = (1, 0), z
        for _ in range(5):
            v, w = w, add(scale(mul(z, w), 2), scale(v, -1))
        return w

    values = [cheb(k) for k in range(15)]
    assert values[0] == (1, 0) and values[1] == (-1, 0)
    assert all(bounded(z, 1) for z in values)
    total = 0
    for j in range(15):
        coeff = []
        row = values[j:]
        while row:
            assert bounded(row[0], 2**len(coeff))
            if len(coeff) > 6:
                assert row[0] == (0, 0)
            coeff.append(row[0])
            row = [add(b, scale(a, -1)) for a, b in zip(row, row[1:])]
        for k in range(15-j):
            result = (0, 0)
            for i in range(min(k, 6)+1):
                result = add(result, scale(coeff[i], comb(k, i)))
            assert result == values[j+k]
            total += 1
    print("Exact Chebyshev/Newton examples:", total)


if __name__ == "__main__":
    constants()
    divisor_identity()
    local_factors()
    newton()

