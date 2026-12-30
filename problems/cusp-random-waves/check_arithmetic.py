#!/usr/bin/env python3
"""Finite arithmetic checks for the high-cusp random-wave manuscript.

Run with Python 3.9+ and no dependencies. All operations use exact integers
or fractions. X is a formal Hecke eigenvalue, U_j means U_j(X/2), and z
is a second variable. This checks the indicated finite ranges only. It
does not verify spectral estimates, limit theorems, or novelty.
"""

from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from math import comb, gcd, isqrt, prod

PRIMES = (2, 3, 5, 7, 11, 17, 31)
ORDER = 16
ZERO, ONE, X = (), (1,), (0, 1)
totals = Counter()


def check(label, actual, expected, *indices):
    if actual != expected:
        raise AssertionError((label, indices, actual, expected))
    totals[label] += 1


# Polynomials in ascending powers of X. The empty tuple is zero.
def poly(coeffs):
    out = list(coeffs)
    while out and not out[-1]:
        out.pop()
    return tuple(out)


def add(*terms):
    out = [0] * max(map(len, terms), default=0)
    for term in terms:
        for i, a in enumerate(term):
            out[i] += a
    return poly(out)


def scale(c, a):
    return poly(c * x for x in a)


@lru_cache(None)
def mul(a, b):
    out = [0] * (len(a) + len(b))
    for i, u in enumerate(a):
        if u:
            for j, v in enumerate(b):
                out[i + j] += u * v
    return poly(out)


@lru_cache(None)
def U(j):
    if j == 0:
        return ONE
    if j == 1:
        return X
    return add(mul(X, U(j - 1)), scale(-1, U(j - 2)))


def at(a, i):
    return a[i] if 0 <= i < len(a) else ZERO


def convolution(a, b, j):
    """Coefficient of z^j in the product of two series."""
    return add(*(mul(at(a, i), at(b, j-i)) for i in range(j + 1)))


@lru_cache(None)
def st(a):
    # Sato-Tate moments of X=2cos(theta) are Catalan in even degree.
    return sum(a[2*j] * (comb(2*j, j) // (j+1))
               for j in range((len(a)+1)//2))


@lru_cache(None)
def tilt(a):
    # Integrate a(X) against D(z) dST, D(z) = sum U_{2j} z^j.
    # Orthogonality truncates the integral at degree(a)/2.
    return tuple(st(mul(a, U(2*j))) for j in range((len(a)+1)//2))


def plan(a, p):
    return sum((Q(c, p**j) for j, c in enumerate(tilt(a))), Q(0))


def check_hecke():
    for i in range(2*ORDER + 1):
        for j in range(2*ORDER + 1):
            product = mul(U(i), U(j))
            rhs = add(*(U(i+j-2*k) for k in range(min(i, j)+1)))
            check('Hecke multiplication', product, rhs, i, j)
            check('Sato-Tate orthogonality', st(product), int(i == j), i, j)
    for j in range(ORDER + 1):
        check('square divisor identity', mul(U(j), U(j)),
              add(*(U(2*i) for i in range(j+1))), j)


def check_young():
    # A(z) D(z) = 1+z and (1-z) sum U_j^2 z^j = D(z).
    A = (ONE, (2, 0, -1), ONE)
    D = [U(2*j) for j in range(ORDER+1)]
    V = [mul(U(j), U(j)) for j in range(ORDER+1)]
    for j in range(ORDER+1):
        check('Euler denominator', convolution(A, D, j),
              ONE if j in (0, 1) else ZERO, j)
        check('Euler square series', add(V[j], scale(-1, at(V, j-1))), D[j], j)

    # For v >= 1, multiply Young's local numerator by (1-z).
    # Relative to the restricted d-sum, the extra term is
    # V_{v-1} z^{v-1} (p z - 1)/(p-1). It vanishes at z=1/p only.
    for v in range(1, ORDER):
        tail = [ZERO if j < v else D[j] for j in range(ORDER+1)]
        for j in range(ORDER+1):
            rhs = D[v] if j == v else scale(-1, D[v-1]) if j == v+1 else ZERO
            check('restricted Euler numerator', convolution(A, tail, j), rhs, v, j)
        for p in PRIMES:
            young = [ZERO if j < v else V[j] for j in range(ORDER+1)]
            young[v-1] = scale(Q(-1, p-1), V[v-1])
            for j in range(ORDER+1):
                lhs = add(young[j], scale(-1, at(young, j-1)))
                extra = Q(p * (j == v) - (j == v-1), p-1)
                check('Young correction', lhs, add(tail[j], scale(extra, V[v-1])), p, v, j)
            z = Q(1, p)
            # Evaluate the finite complementary sum instead of truncating
            # the infinite tail. Clear the denominator 1+z on both sides.
            omitted = add(*(scale(z**j, V[j]) for j in range(v)),
                          scale(z**(v-1)/(p-1), V[v-1]))
            Az = add(*(scale(z**j, a) for j, a in enumerate(A)))
            lhs = add((1+z,), scale(z-1, mul(Az, omitted)))
            rhs = scale(z**v, add(D[v], scale(-z, D[v-1])))
            check('Young factor at s=1', lhs, rhs, p, v)


def check_plancherel():
    for p in PRIMES:
        for i in range(ORDER+1):
            for j in range(ORDER+1):
                # Local version of the natural Hecke trace kernel.
                rhs = Q(0)
                if (i+j) % 2 == 0:
                    rhs = Q(sum(p**k for k in range(min(i, j)+1)), p**((i+j)//2))
                check('Plancherel kernel', plan(mul(U(i), U(j)), p), rhs, p, i, j)

    def factors(n):
        out = {}
        d = 2
        while d*d <= n:
            while n % d == 0:
                out[d] = out.get(d, 0) + 1
                n //= d
            d += 1
        if n > 1:
            out[n] = 1
        return out

    fact = {n: factors(n) for n in range(1, 65)}
    for m, a in fact.items():
        for n, b in fact.items():
            lhs = prod(plan(mul(U(a.get(p, 0)), U(b.get(p, 0))), p)
                       for p in a.keys() | b.keys())
            g, r = gcd(m, n), isqrt(m*n)
            sigma = sum(d for d in range(1, g+1) if g % d == 0)
            check('natural trace kernel', lhs, Q(sigma, r) if r*r == m*n else 0, m, n)


def check_fourth():
    V = [mul(U(j), U(j)) for j in range(ORDER+1)]
    fourth = [mul(v, v) for v in V]
    C = [convolution((ONE, (-2,), ONE), fourth, j) for j in range(ORDER+1)]
    check('fourth product linear coefficient', C[1], (-2, 0, 0, 0, 1))
    check('ratio linear coefficient', add(C[1], scale(-2, U(2))), (0, 0, -2, 0, 1))
    for j, a in enumerate(fourth):
        check('Sato-Tate fourth powers', st(a), j+1, j)
        check('weighted fourth powers', st(mul(U(2), a)), 3*j, j)
        # Under p-Plancherel E(C/D^2) = E_ST(C/D).
        # Multiply by 1+z to obtain 1+z-2z^2.
        lhs = st(convolution(C, (ONE, (2, 0, -1), ONE), j))
        check('ratio mean series', lhs, {0: 1, 1: 1, 2: -2}.get(j, 0), j)

    # Strip the two divisor series from the two-variable local moment.
    # Reinsert them independently to recover every coefficient tested.
    for p in PRIMES:
        H = [[plan(mul(a, b), p) for b in C[:9]] for a in C[:9]]
        check('fourth product mean', plan(fourth[1], p),
              2 + Q(3, p) + Q(1, p*p), p)
        for i, j in ((1, 0), (0, 1)):
            check('bivariate linear terms', H[i][j], Q(3, p) + Q(1, p*p), p, i, j)
        for i in range(9):
            for j in range(9):
                recovered = sum((i-r+1)*(j-s+1)*H[r][s]
                                for r in range(i+1) for s in range(j+1))
                check('bivariate divisor convolution', recovered,
                      plan(mul(fourth[i], fourth[j]), p), p, i, j)


if __name__ == '__main__':
    check_hecke()
    check_young()
    check_plancherel()
    check_fourth()
    print('Finite exact checks only. Formal series through degree', ORDER)
    print('Young exponents 1..15. Bivariate degrees 0..8. Primes', PRIMES)
    for name, count in totals.items():
        print(f'{name:<38} {count:5d}')
    print(f'PASS  {sum(totals.values())} identities checked')
