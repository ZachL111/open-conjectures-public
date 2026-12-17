"""Exact toy cases for the finite steps of the cyclotomic sieve."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, gcd, isqrt, lcm, prod


def primes(n):
    return [p for p in range(2, n + 1)
            if all(p % k for k in range(2, isqrt(p) + 1))]


def phi(n):
    return sum(gcd(a, n) == 1 for a in range(1, n + 1))


def order(n, r):
    if n % r == 0:
        return 0
    k, u = 1, n % r
    while u != 1:
        u = (u * n) % r
        k += 1
    return k


def cyclotomic():
    roots = divisibilities = 0
    for r in primes(151):
        counts = Counter(order(n, r) for n in range(r))
        for j in range(1, 25):
            assert counts[j] == (phi(j) if (r - 1) % j == 0 else 0)
            roots += 1
    for p in primes(31):
        values = {}
        for j in range(1, 25):
            d = prod(v for k, v in values.items() if j % k == 0)
            f, rem = divmod(p**j - 1, d)
            assert rem == 0
            values[j] = f
            for r in primes(151):
                if order(p, r) == j:
                    assert f % r == 0
                if j in primes(24) and f % r == 0:
                    assert r == j or order(p, r) == j
                divisibilities += 1
    print("Root counts and factor checks", roots, divisibilities)


def overlap():
    # Average over one complete period in place of a prime interval.
    J = range(1, 11)
    period = lcm(*J)
    w = {j: Q(j + 2, 3) for j in J}
    h = {j: Q(1, 1 + j % 3) for j in J}
    R = max(sum(phi(gcd(j, k)) * w[k] for k in J) for j in J)
    H = sum(w[j] * h[j] for j in J)
    z = [sum(j * w[j] * h[j] for j in J if n % j == 0)
         for n in range(period)]
    moment = sum(v*v for v in z) / period
    # The uniform integer model has gcd in place of phi(gcd).
    assert moment == sum(gcd(j, k) * w[j] * h[j] * w[k] * h[k]
                         for j in J for k in J)
    bound = max(sum(gcd(j, k) * w[k] for k in J) for j in J)
    assert moment <= H * bound
    for j in J:
        for k in J:
            assert phi(j) * phi(k) == phi(gcd(j, k)) * phi(lcm(j, k))
    formal = sum(phi(gcd(j, k)) * w[j] * h[j] * w[k] * h[k]
                 for j in J for k in J)
    assert formal <= R * H
    print("Progression overlap", period, formal, R * H)


def sieve():
    trials = 0
    for j in (1, 2, 3, 5):
        primeset = [r for r in primes(41) if r > j + 1 and (r-1) % j == 0][:5]
        for alpha in (Q(1, 3), Q(2, 3), Q(1)):
            value = 0
            for mask in product((0, 1), repeat=len(primeset)):
                rho = {r: 1 + phi(j)*b for r, b in zip(primeset, mask)}
                V = prod(1-Q(rho[r], r) for r in primeset)
                prob = prod(alpha if b else 1-alpha for b in mask)
                value += prob * V
                for level in (5, 79, 1000):
                    G = mass = 0
                    for k in range(len(primeset)+1):
                        for subset in combinations(primeset, k):
                            if prod(subset) > level:
                                continue
                            G += prod(Q(rho[r], r-rho[r]) for r in subset)
                            mass += prod(Q(rho[r], r) if r in subset
                                         else 1-Q(rho[r], r) for r in primeset)
                    assert mass == V * G
                    trials += 1
            assert value == prod(1 - (1 + alpha*phi(j))/r for r in primeset)
    print("Random sieve products", trials)


def orders():
    # Two orders coexist at r=31 but cannot occur at the same residue.
    rs = (7, 11, 13, 31)
    js = (3, 5)
    counts = Counter()
    counts_mod = {r: [order(i, r) for i in range(r)] for r in rs}
    for n in range(prod(rs)):
        hits = [counts_mod[r][n % r] for r in rs]
        counts[tuple(hits.count(j) for j in js)] += 1
    by_model = Counter()
    for choices in product((0,) + js, repeat=len(rs)):
        mass = 1
        for j, r in zip(choices, rs):
            a = {k: (k - 1) if (r-1) % k == 0 else 0 for k in js}
            mass *= a[j] if j else r-sum(a.values())
        by_model[tuple(choices.count(j) for j in js)] += mass
    assert counts == by_model
    for s in (0, 1, 2):
        exact = counts[(s, s)]
        total = 0
        for k in range(len(rs)+1):
            for (a, b), mass in counts.items():
                if a >= s and b >= s:
                    total += (-1)**k * mass * comb(a, s)*comb(b, s)*comb(a+b-2*s, k)
            assert (-1)**k * (total-exact) >= 0
        assert total == exact
    print("Joint order distribution and Bonferroni bounds", prod(rs),
          [counts[(s, s)] for s in range(3)])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    cyclotomic()
    overlap()
    sieve()
    orders()
