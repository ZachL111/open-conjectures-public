"""Exact finite consistency tests. Use Python 3.11+ with assertions enabled."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, factorial, gcd, prod


def exp_lower(x):
    return sum(x**j / factorial(j) for j in range(13))


def constants():
    for w, expected, tau in [
            (3, 4, Q(3,2)), (105, 192, Q(35,32)),
            (315, 624, Q(105,104)), (1155, 2304, Q(385,384))]:
        sigma = sum(d for d in range(1, w+1) if w % d == 0)
        assert sigma == expected and sigma < 2*w
        assert Q(2*w, sigma) == tau
    print("Four prescribed parts passed")
    assert exp_lower(Q(13, 5)) > 13
    t0 = Q(217527, 100000)
    assert 4**2803 > t0**5000
    assert (t0 - 2) / (2 * t0) > Q(1, 25)
    low = Q(17, 5)
    high = low + Q(1, 3)
    assert high == Q(56, 15)
    upper = high / 2000 + 1 / exp_lower(low) + high**13 / factorial(13)
    assert upper < Q(1, 25)
    print("Rational upper bound in millionths", -int(-upper * 10**6 // 1))
    for hits in range(65):
        h = sum((-1)**i * comb(hits, i) for i in range(13))
        assert int(not hits) <= h <= int(not hits) + comb(hits, 13)
    print("Bonferroni checks for 0 through 64 hits passed")


def small_products():
    # Direct enumeration in independent model using distinct order-three classes.
    primes = (7, 13, 19, 31, 37, 43, 61, 67, 73, 79, 97, 103, 109, 127, 139, 151)
    probabilities = []
    for p in primes:
        assert all(p % k for k in range(2, p))
        roots = [q for q in range(1, p) if (1 + q + q*q) % p == 0]
        assert len(roots) == 2
        probabilities.append(Q(len(roots), p-1))
    mu = sum(probabilities)
    partial = sum((-1)**j * sum(prod(t) for t in combinations(probabilities, j))
                  for j in range(13))
    full = prod(1 - z for z in probabilities)
    assert full <= partial <= full + mu**13/factorial(13)
    print("Order-three root counts and independent avoidance passed")


def cost():
    count = 0
    for i,j in product(range(101), repeat=2):
        c = 2 if not (i % 2 or j % 2) else 1
        W = i + j + min(i,j) + gcd(i+1,j+1) - 1
        assert W >= c * (int(i+j > 0) + 3 * int(min(i,j) > 0))
        assert W >= c * (4 * int(i > 0) - 3 * int(i > 0 and j == 0))
        assert W >= c * (4 * int(j > 0) - 3 * int(j > 0 and i == 0))
        count += 1
    print("Exponent pairs", count)


def geometric(p, a):
    return sum(p**j for j in range(a+1))


def determinants():
    # Recompute sigma by summing divisors indexed by independent exponent choices.
    P = (3, 5, 7, 11)
    rows = list(product(range(4), repeat=len(P)))
    n = {r: prod(p**j for p,j in zip(P,r)) for r in rows}
    sigma = {r: sum(d for d in n.values() if n[r] % d == 0) for r in rows}
    distinct, extra = 0, 0
    for I,J in combinations(rows, 2):
        delta = (sigma[I]-2*n[I])*n[J] - (sigma[J]-2*n[J])*n[I]
        T = prod(geometric(p, gcd(i+1,j+1)-1) for p,i,j in zip(P,I,J))
        G = gcd(n[I],n[J])
        ri = sigma[I] // T
        rj = sigma[J] // T
        assert T*ri == sigma[I] and T*rj == sigma[J]
        u = prod(geometric(p,i) for p,i,j in zip(P,I,J) if j == 0)
        v = prod(geometric(p,j) for p,i,j in zip(P,I,J) if i == 0)
        assert ri % u == rj % v == 0
        assert delta % (G*T*gcd(ri,rj)) == 0
        if delta:
            distinct += 1
            extra += gcd(u,v) > 1
    print("Nonzero determinants", distinct)
    print("Nonzero cases with common exclusive factor", extra)
    assert extra > 0


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use assertions.")
    constants()
    small_products()
    cost()
    determinants()
