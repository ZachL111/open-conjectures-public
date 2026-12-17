"""Illustrations of local counts and the integral determinant, Python 3.10+."""
from itertools import combinations
from math import factorial, isqrt, lcm, prod


def prime(p):
    return p >= 2 and all(p % j for j in range(2, isqrt(p) + 1))


def units():
    trials = accepted = equal = 0
    for p in range(3, 48, 2):
        if not prime(p):
            continue
        for e in (0, 1, 2):
            pe = p**(e + 1)
            rep = (p * pe - 1) // (p - 1)
            for u in (1, 2):
                k = u * p**e * (p - 1)
                total = 0
                for m in range(1, 4 * p**2 + 1):
                    a, r = divmod(m, p)
                    x = pow(m, k, pe)
                    if r and m >= 5 and m % 2:
                        trials += 1
                        d = r - 2
                        b, rem = divmod(m - 2 - d * rep, p * pe)
                        assert (total == x) == (rem == 0)
                        if rem == 0:
                            accepted += 1
                            assert b >= 0 and (e % 2 or b % 2)
                            B, rem0 = divmod(m - 2 - d * (p + 1), p**2)
                            assert not rem0 and B % 2 and B >= 1
                            assert (m - 2 - B) % (p + 1) == 0
                            assert m >= p**2 - p + 1
                            if m <= p**2:
                                assert m == p**2 - p + 1
                                equal += 1
                            if 2 * p**2 >= m:
                                assert B == 1
                    total = (total + x) % pe
    print('Unit tests:', trials, 'local matches:', accepted,
          'square-root equalities:', equal)


def det(matrix):
    # Exact fraction-free elimination, with row pivots.
    A = [row[:] for row in matrix]
    t = len(A)
    sign, div = 1, 1
    for j in range(t - 1):
        i = next(i for i in range(j, t) if A[i][j])
        if i != j:
            A[i], A[j] = A[j], A[i]
            sign *= -1
        pivot = A[j][j]
        for i in range(j + 1, t):
            for h in range(j + 1, t):
                A[i][h], rem = divmod(pivot * A[i][h] - A[i][j] * A[j][h], div)
                assert rem == 0
        div = pivot
    return sign * A[-1][-1]


def determinants():
    tests = 0
    for t in range(2, 10):
        for ps in combinations([3, 5, 7, 11, 13, 17, 19, 23, 29], t):
            H = lcm(*(p + 1 for p in ps))
            K = lcm(*(p - 1 for p in ps))
            for r in range(1, t):
                s = t - r
                rows = [[(H // (p + 1))**a for a in range(1, r + 1)] +
                        [(K // (p - 1))**a for a in range(1, s + 1)] for p in ps]
                value = abs(det(rows))
                num = (2**(r*s) * H**(r*(r+1)//2) * K**(s*(s+1)//2)
                       * prod(q - p for p, q in combinations(ps, 2)))
                den = prod((p + 1)**r * (p - 1)**s for p in ps)
                assert value > 0 and value * den == num
                assert value % prod(factorial(a) for b in (r, s)
                                    for a in range(1, b + 1)) == 0
                tests += 1
    print('Determinant checks:', tests)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    units()
    determinants()
