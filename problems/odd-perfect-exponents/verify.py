"""Small exact checks of the forbidden residues and sieve weights."""
from fractions import Fraction
from itertools import combinations
from math import isqrt, prod


def primes(limit):
    return [n for n in range(2, limit+1)
            if all(n % i for i in range(2, isqrt(n)+1))]


def order_checks():
    orders = divisibility = 0
    for j in primes(19)[1:]:
        for r in primes(251):
            roots = {a for a in range(r)
                     if sum(pow(a, t, r) for t in range(j)) % r == 0}
            expected = {a for a in range(2, r) if pow(a, j, r) == 1}
            if r == j:
                expected.add(1)
            assert roots == expected
            if (r-1) % j == 0:
                assert len(roots) == j-1
            orders += 1
        for p in primes(100)[1:]:
            base = sum(p**i for i in range(j))
            for k in range(1, 6):
                assert sum(p**i for i in range(k*j)) % base == 0
                divisibility += 1
    print("Root sets and cyclotomic divisibilities", orders, divisibility)


def sieve_checks():
    cases = subsets = 0
    primeset = primes(29)
    for j in (3, 5, 7):
        for m in (1, 3, 5, 7):
            for deleted in (set(), {7, 11, 29}):
                # At a toy cutoff use all eligible roots, apart from the
                # omitted progression modulus and the deleted order classes.
                rho = {p: 0 if p == m else
                       j if (p-1) % j == 0 and p not in deleted else 1
                       for p in primeset}
                for w in (30, 100, 1000):
                    G = Fraction(0)
                    num = 0
                    for k in range(len(primeset)+1):
                        for D in combinations(primeset, k):
                            if prod(D) > w:
                                continue
                            G += prod(Fraction(rho[p], p-rho[p]) for p in D)
                            num += prod(rho[p] if p in D else p-rho[p]
                                        for p in primeset)
                            subsets += 1
                    V = prod(Fraction(p-rho[p], p) for p in primeset)
                    assert G*V == Fraction(num, prod(primeset))
                    assert 0 < G*V <= 1
                    cases += 1
    print("Random-product identities and retained subsets", cases, subsets)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    order_checks()
    sieve_checks()
