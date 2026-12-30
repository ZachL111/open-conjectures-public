"""Exact checks of the finite identities for short trace intervals. Python 3.10+."""

from collections import Counter
from functools import cache
from itertools import combinations_with_replacement, product
from math import factorial, gcd, prod


@cache
def character(ell):
    squares = {x*x % ell for x in range(1, ell)}
    return (0,) + tuple(1 if a in squares else -1 for a in range(1, ell))


@cache
def complete(ell, shifts):
    """Evaluate the quadratic-extension formula."""
    chi = character(ell)
    d = chi.index(-1)
    # In F_{ell^2} write x = a+b sqrt(d). The quadratic character of
    # P(x) is the base-field character of its norm, including at zero.
    first = sum(chi[prod(a+i for i in shifts) % ell] for a in range(ell))
    second = sum(chi[prod((a+i)**2-d*b*b for i in shifts) % ell]
                 for a, b in product(range(ell), repeat=2))
    doubled = first**2 + second
    assert doubled % 2 == 0
    return doubled // 2


def check_complete():
    tests = 0
    for ell in (3, 5, 7, 11, 13, 17, 19):
        chi = character(ell)
        for degree in range(1, 7):
            for shifts in combinations_with_replacement(range(5), degree):
                brute = sum(prod(chi[((a+i)**2-4*p) % ell] for i in shifts)
                            for p, a in product(range(ell), repeat=2))
                assert brute == complete(ell, shifts), (ell, shifts)
                tests += 1
    print(f"Quadratic-extension identity passed for {tests} shift multisets.")


def check_moments():
    tests = rows = 0
    for ell, r in ((3, 5), (3, 7), (3, 11), (5, 7), (5, 11), (7, 11)):
        q = ell*r
        chi = [character(ell)[x % ell]*character(r)[x % r] for x in range(q)]
        for h, k in product(range(1, 7), range(1, 4)):
            degree = 2*k
            brute = 0
            for p in range(q):
                terms = [chi[(a*a-4*p) % q] for a in range(q)]*2
                sums = [sum(terms[a:a+h]) for a in range(q)]
                moment = sum(s**degree for s in sums)
                a = max(range(q), key=lambda j: abs(sums[j]))
                m = abs(sums[a])
                for j in range(m//4+1):
                    assert 2*abs(sums[(a+j) % q]) >= m
                assert m**(degree+1) <= 2**(degree+2)*moment
                rows += 1
                brute += moment
            expanded = 0
            for shifts in combinations_with_replacement(range(h), degree):
                ways = factorial(degree)//prod(factorial(n) for n in Counter(shifts).values())
                expanded += ways*complete(ell, shifts)*complete(r, shifts)
            assert expanded == brute, (q, h, k)
            tests += 1
    print(f"CRT expansion passed for {tests} even moments.")
    print(f"Translation and maximum bounds passed for {rows} residue rows.")


@cache
def counts(q):
    """Unnormalized trace counts by determinant, enumerating matrices."""
    table = [[0]*q for _ in range(q)]
    for a, b, c, d in product(range(q), repeat=4):
        table[(a*d-b*c) % q][(a+d) % q] += 1
    return table


def check_matrices():
    cells = tests = 0
    for ell, depth in ((2, 1), (2, 2), (2, 3), (3, 1), (3, 2),
                       (3, 3), (5, 1), (5, 2), (7, 1), (11, 1)):
        q = ell**depth
        for p, row in enumerate(counts(q)):
            if p % ell == 0:
                continue
            assert sum(row) == q**3 - q**3//ell**2
            for t, n in enumerate(row):
                # For bc = -(a^2-ta+p), count b by its valuation.
                roots = [sum((a*a-t*a+p) % m == 0 for a in range(m))
                         for m in (ell**j for j in range(depth+1))]
                main = sum(roots[j]*(q//ell**j) for j in range(depth))
                assert n == (q-q//ell)*main + q*roots[-1]
                cells += 1
    for ell, r in ((3, 5), (3, 7), (5, 7)):
        q = ell*r
        for shifts, power in product(((0,), (0, 1), (-1, 0, 2)), (1, 2)):
            def total(m):
                return sum(prod(row[(t+i) % m] for i in shifts)**power
                           for p, row in enumerate(counts(m)) if gcd(p, m) == 1
                           for t in range(m))
            assert total(q) == total(ell)*total(r)
            tests += 1
    print(f"Matrix counts passed for {cells} trace and determinant cells.")
    print(f"Shifted matrix CRT identities passed for {tests} moments.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable the checks.")
    check_complete()
    check_moments()
    check_matrices()
