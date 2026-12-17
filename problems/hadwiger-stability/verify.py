"""Exact scalar checks and finite examples for Illumination and the largest additive set."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import factorial


def estimates():
    assert F(6, 5)*F(30, 28) < F(4, 3)
    assert F(30, 29)*F(56, 50) < F(4, 3)
    assert sum(F(1, factorial(i)) for i in range(5)) > F(8, 3)
    assert sum(F(7, 10)**i/factorial(i) for i in range(4)) > 2
    assert F(10, 3)*F(5, 8)-1 > F(3, 2)*F(7, 10)
    assert F(95, 96) + F(1, 128) < 1
    for lam, m in [(8, 28), (9, 29)]:
        left = F(57, 128) * F(4, 3)**m
        right = (4+4*lam+2*(m-1).bit_length())*m+14
        print('Local threshold', lam, m, left, '>=', right)
        assert left >= right
    cost = F(3**27+1,2**27)/2**16 + F(3**28+1,2**28)/2**42/(1-F(3, 4))
    assert cost < F(9, 10)
    print('Ternary normalized cost <=', cost, '< 9/10')


def faces():
    for s in range(2, 10001):
        a = (s+1)//2
        u = s//2 - (s+1).bit_length()
        assert 2*(a+1) <= (s+1)*(2*a+2-s)
        assert s-a-u == (s+1).bit_length()
        assert 2**(s-a-u) >= s+2
    assert 67-27 == 40 and 2**(40-20-16) == 16
    assert 44*(16-1) > 41*16
    for q in range(101):
        s = 98 + 4*q
        assert 128*2**q - 29 - q >= s
        assert s//2 - (s+1).bit_length() >= 42+q
    print('Binary code parameter checks through s = 10000')
    print('Threshold schedule checked through q = 100')


def finite():
    # Verify all sign mismatch subsets for distinct polymatroid greedy vectors,
    # using priorities on a grid straddling the gap threshold.
    V = frozenset(range(5))
    sets = [frozenset(a) for k in range(6) for a in combinations(V, k)]
    samples = [
        [((2, 3, 4, 5, 6), 7)],
        [((2, 2, 2, 2, 2), 5), ((2, 1, 0, 0, 0), 1)],
        [((1, 1, 1, 1, 1), 2), ((2, 0, 0, 1, 0), 2), ((1, 1, 2, 3, 1), 4)],
        [((3, 2, 5, 4, 4), 9), ((2, 3, 2, 3, 4), 5)]
    ]
    vectors = checks = tests = 0
    for layers in samples:
        f = {A: sum(min(cap, sum(w[i] for i in A)) for w, cap in layers) for A in sets}
        a = [f[frozenset({i})] for i in V]
        assert all(f[frozenset({i, j})] > a[i] for i, j in permutations(V, 2))
        k = 5 - max(len(A) for A in sets if sum(a[i] for i in A) == f[A])
        xs = set()
        for order in permutations(V):
            x = [0] * 5
            A = frozenset()
            for i in order:
                x[i] = f[A | {i}] - f[A]
                A = A | {i}
            xs.add(tuple(x))
        for x in sorted(xs):
            vectors += 1
            full = {i for i in V if x[i] == a[i]}
            zero = {i for i in V if x[i] == 0}
            assert k <= 5 - len(full) < 8
            tight = [A for A in sets if A and f[A] == sum(x[i] for i in A)]
            pred = [next(A for A in tight if i in A) - {i} for i in V]
            assert all(len(pred[i]) >= 2 for i in zero)
            for bad in (A for A in sets if zero <= A and not A & full):
                for t in product((0, 1, 2, 4), repeat=5):  # Priorities t_i / 32.
                    tests += 1
                    if any(max(t[j] for j in pred[i]) < t[i]+2 for i in bad):
                        continue
                    weights = [9**(z//2) for z in t]
                    assert all(sum((-1 if i in bad else 1)*weights[i] for i in A) > 0
                               for A in tight)
                    checks += 1
    assert checks > 0
    print('Unsigned greedy vectors', vectors, 'grid trials', tests, 'successful tests', checks)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    estimates()
    faces()
    finite()
    print('All checks passed.')
