"""Exact arithmetic checks for Three prime pairs. No search for a solution."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd, lcm, prod
from random import Random


s = (2, -2, 1, -1)
ell = (2, 4, 1, 1)
c = (1, 1, 2, 4)
assert [x - e * d for x, e, d in zip(s, ell, c)] == [0, -6, -1, -5]
table = {}
deletions = {1: set(), 2: set()}
for i, (si, e, ci) in enumerate(zip(s, ell, c), 1):
    for j, sj in enumerate(s, 1):
        d = ci + Q(2 * (sj - si), e)
        if d > 0 and d.denominator == 1:
            table[i, j] = int(d)
            for m in (1, 2):
                n = (2 * m - si) * pow(e, -1, 3) % 3
                if not any((d*p*p*q*q - n*(p+q) - ci*p*q) % 3 == 0
                           for p, q in product((1, 2), repeat=2)):
                    deletions[m].add((i, j))
assert table == {(1, 1): 1, (2, 1): 3, (2, 2): 1,
                 (3, 1): 4, (3, 3): 2, (4, 1): 10,
                 (4, 2): 2, (4, 3): 8, (4, 4): 4}
assert deletions == {1: {(2, 2), (3, 3)},
                     2: {(1, 1), (2, 1), (4, 1), (4, 4)}}
print("table", table)
for m in (1, 2):
    print("for m =", m, "mod 3, delete", sorted(deletions[m]))

deletions5 = {m: set() for m in range(1, 5)}
for (i, j), d in table.items():
    for m in range(1, 5):
        n = (2*m-s[i-1]) * pow(ell[i-1], -1, 5) % 5
        if not any((d*p*p*q*q - n*(p+q) - c[i-1]*p*q) % 5 == 0
                   for p, q in product(range(1, 5), repeat=2)):
            deletions5[m].add((i, j))
assert deletions5 == {1: {(4, 2)}, 2: {(3, 1), (4, 1)},
                      3: {(2, 1), (4, 2)}, 4: {(3, 1), (4, 3)}}
for m in range(1, 5):
    print("for m =", m, "mod 5, delete", sorted(deletions5[m]))

primes = (5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43)
# Choose Y by CRT to force the two local congruences. No equation is assumed.
count = 0
for i, (si, e, ci) in enumerate(zip(s, ell, c)):
    for p, q in combinations(primes, 2):
        for j in range(7):
            Y = -ci * pow(p+q, -1, p*q) % (p*q) + j*p*q
            n = Y*p*q
            D, rem = divmod(Y*(p+q)+ci, p*q)
            assert rem == 0 and Y <= D*p <= 6*Y
            a = D*p-Y
            L = (p-1)*(q-1)
            T = e*L*(Y+D)
            F = e*n+si-T
            assert a*q == Y*p+ci and n == a*q*q-ci*q
            assert F == si+e*(D*(q-1)+a-ci)
            C = Q(a, e*D*D)
            v = e*a+si-e*(ci+D)
            assert v == (e*D)**2*C-e*D+(si-e*ci)
            assert e*n+si == C*(F-v)**2-Q(ci, D)*(F-v)+si
            k = lcm(p-1, q-1)*(j+1)
            h = L//gcd(k, L)
            assert all(x % h == 0 for x in (p-1, q-1, k, D-2*n-ci))
            A, B = (4//e)*(k*h//L), h*(Y+D)
            assert A*T == 4*k*B
            for sj, ej in zip(s, ell):
                num = e*n+si-sj
                if num % ej == 0:
                    Xj = gcd(k, num//ej)
                    assert (e*(D-ci)-2*(sj-si)) % gcd(h, Xj) == 0
            count += 1
print("local pair tests", count)


def H(x, y, z):
    return x*x+y*y+z*z-2*(x*y+y*z+z*x)


rng = Random(101)
for _ in range(500):
    A, B, p = [[rng.randrange(1, 10**6) for _ in range(3)] for _ in range(3)]
    t = Q(rng.randrange(-100, 100), 37)
    Z = [a-t*b for a, b in zip(A, B)]
    minors = []
    ratios = []
    for i in range(3):
        j, k = (i+1) % 3, (i+2) % 3
        d = A[j]*B[k]-A[k]*B[j]
        assert d == Z[j]*B[k]-Z[k]*B[j]
        minors.append(d)
        ratios.append(Q(max(p[j], p[k]), min(p[j], p[k])))
    assert prod(minors)**2 == H(*(b*z*d*d for b, z, d in zip(B, Z, minors)))
    assert prod(ratios) == Q(max(p), min(p))**2
print("shear, three-minor identity and ratio tests", 500)

# Work in exponents of m. Bounds are evaluated at the worst endpoints.
lo, hi, small = Q(13, 50), Q(29, 100), Q(1, 250)
assert 65*small > 1-3*lo and 4*lo > 1
amin, amax = 4*lo-1, 4*hi-1+2*small
fmin = 1-2*hi
assert (amin, amax, fmin) == (Q(".04"), Q(".168"), Q(".42"))
assert 3*hi-1+small == -Q(".126")
assert 2*amax-fmin == -Q(".084") < -4*small
assert amin > small
assert 4*(16-1)+4 == 64
assert (1-3*hi)/65 == Q(1, 500)
assert (1-3*Q(2, 7))/(65*3) == Q(1, 1365)
assert Q(2, 7)-Q(1, 17500) > lo and Q(2, 7)+Q(6, 17500) < hi
assert Q(7, 2)*10 == 35 and 500*35 == 17500
assert (Q(1, 500)-Q(35, 40000))/3 > Q(1, 3000)
print("height and size inequalities passed")
