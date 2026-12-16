"""Reproduce all finite checks using standard Python with assertions enabled."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import comb, factorial, perm, prod
from pathlib import Path
from runpy import run_path


def constants():
    # Sections 2, 3, 4 and 5. Work with the upper bound J(1/d) <= 1/d^2.
    assert sum(Q(139, 200)**i / factorial(i) for i in range(9)) > 2
    for d in range(2, 7):
        for p in range(3, 9):
            ell, t = 1+d**(2*p), Q(1, d*d)
            eigen = 1+(ell-1)*t**p
            assert 1-t**p > 0 and eigen == 2
            assert (1-1/eigen)/t == Q(d*d, 2)
    # Check literal biased column laws and pair marginals on small cubes.
    for ell in range(2, 9):
        for d in range(2, 7):
            law = [(x, prod(d+i for i in x)) for x in product((-1, 1), repeat=ell)]
            den = (2*d)**ell
            assert sum(w for x, w in law) == den
            for i, j in combinations(range(ell), 2):
                assert sum(w*x[i]*x[j] for x, w in law)*d*d == den
    r, s = Q(367, 1000), Q(51, 100)
    a, t = Q(139, 100), Q(1999, 1000)
    margins = [Q(1, 2)+r*r/12-a*r, Q(1, 2)-a*s*s, t*r*r-1+2*r, t*s*s-1+s]
    assert min(margins) > 0
    assert Q(1, 2)**2*3 + 2*Q(1, 2)**3 == 1
    for p in range(5, 102, 2):
        q = 1-Q(1, p-1)
        assert p*q**(p-1) >= Q(p, 4) > 1
    print("Small projection and sector margins:", *(str(x) for x in margins))
    print("Entropy construction, biased columns and tangent tests passed.")


def overlap_and_counts():
    # Section 7. Pair products have identity covariance, even with shared indices.
    for k in range(2, 9):
        products = [tuple(x[i]*x[j] for i, j in combinations(range(k), 2))
                    for x in product((-1, 1), repeat=k)]
        marks = list(zip(*products))
        assert all(sum(z) == 0 for z in marks)
        for i, z in enumerate(marks):
            for j, w in enumerate(marks):
                assert sum(a*b for a, b in zip(z, w)) == (i == j)*2**k
    cases = 0
    for n in range(30):
        for k in range(n+1):
            partial = 0
            for j in range(32):
                assert perm(n, k+j) == perm(n, k)*comb(n-k, j)*factorial(j)
                partial += (-1)**j*comb(n-k, j)
                target = 1 if n == k else (-1)**j*comb(n-k-1, j)
                assert partial == target
                assert (-1)**j*(partial-int(n == k)) >= 0
                cases += 1
    print("Pair-product covariance through 8 spins and", cases, "inversion tests passed.")


def cycles():
    # Section 8. Each undirected simple cycle defines one square-free monomial.
    # Only identical edge sets pair. E[(A_ij^2 - 1)^2] = 3 - 2 + 1 = 2.
    count = 0
    for n in range(1, 9):
        assert Q(2*n, 2*n) == 1
        assert Q(comb(n, 2)*(3-2+1), n*n) == Q(n-1, n)
        for length in range(3, n+1):
            mult = Counter()
            for path in permutations(range(n), length):
                edges = frozenset(tuple(sorted(e)) for e in zip(path, path[1:]+path[:1]))
                assert len(edges) == length
                mult[edges] += 1
                count += 1
            assert set(mult.values()) == {2*length}
            variance = Q(sum(v*v for v in mult.values()), 2*length*n**length)
            assert variance == Q(perm(n, length), n**length)
    print("Ordered simple cycles checked through n = 8:", count)
    # Put D = U/sqrt(n) in (22) with integral coefficients and orthogonal spins.
    # Test unrestricted cycle sums against the overlap factorization. Bound
    # the change from removing repetitions by the number of colliding pairs.
    cases = 0
    for n in (4, 8):
        for k in (1, 2, 3):
            rows = [[(-1)**((i & h).bit_count()) for i in range(n)] for h in range(k)]
            dot = lambda x, y: sum(a*b for a, b in zip(x, y))
            t = (1, -2, 3)[:k]
            assert all(dot(x, y) == n*(i == j)
                       for i, x in enumerate(rows) for j, y in enumerate(rows))
            u = [[sum(t[h]*rows[h][i]*rows[h][j] for h in range(k))
                  for j in range(n)] for i in range(n)]
            assert sum(u[i][i] for i in range(n)) == n*sum(t)
            assert 2*sum(u[i][j]**2 for i, j in combinations(range(n), 2)) == (
                n*n*sum(a*a for a in t) - n*sum(t)**2)
            for length in range(3, 7):
                full = distinct = 0
                for path in product(range(n), repeat=length):
                    w = prod(u[path[i-1]][path[i]] for i in range(length))
                    full += w
                    if len(set(path)) == length:
                        distinct += w
                assert full == n**length*sum(a**length for a in t)
                assert abs(full-distinct) <= (comb(length, 2)*n**(length-1)
                                              * sum(map(abs, t))**length)
                cases += 1
    print("Cycle shift and collision tests:", cases)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable the checks.")
    constants()
    overlap_and_counts()
    cycles()
    for file in ("tensors.py", "spin_bound.py"):
        run_path(str(Path(__file__).resolve().with_name(file)), run_name="__main__")
    print("All exact checks passed.")
