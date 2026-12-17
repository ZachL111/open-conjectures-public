"""Finite checks for the proof. Uses standard Python, with assertions on."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd, prod


def F(x, y, z):
    return x*y+x*z+y*z


def prime(p):
    return p >= 2 and all(p % d for d in range(2, int(p**0.5)+1))


def lattice():
    n = 0
    for u, v, w in product(range(-7, 8), repeat=3):
        x2, y2, z2 = u-w+v, u-w-v, w
        for a, b, c in product(range(1, 4), repeat=3):
            good = (x2 % (2*a) == 0 and y2 % (2*b) == 0 and z2 % (2*c) == 0)
            if not good:
                continue
            x, y, z = x2//2, y2//2, z2//2
            assert x % a == y % b == z % c == 0
            assert (u, v, w) == (x+y+2*z, x-y, 2*z)
            assert 4*F(x, y, z) == u*u-v*v-w*w
            n += 1
    print("Lattice cases with divisibility conditions:", n)


def local():
    for m in range(1, 42):
        kernel = [(a, b, c) for a, b, c in product(range(m), repeat=3)
                  if (a+b) % m == (b+c) % m == (a+c) % m == 0]
        assert kernel == [(a, a, a) for a in range(m) if 2*a % m == 0]
        assert len(kernel) <= 2
    print("Translation kernels checked for all moduli 1 through 41.")
    # Uniform lifts on each residue imply zero complete unit sums at
    # primitive additive frequencies for the listed higher powers.
    for m in (8, 16, 32, 3, 9, 27, 5, 25, 7, 49, 11, 13, 17, 19, 23, 29):
        units = [k for k in range(m) if gcd(k, m) == 1]
        counts = Counter(F(*t) % m for t in product(units, repeat=3))
        if m in (8, 3):
            assert set(counts) == ({3, 7} if m == 8 else {0, 2})
        elif prime(m):
            assert min(counts[k] for k in range(m)) >= (m-1)*(m-3)
        else:
            p = next(t for t in range(2, m) if m % t == 0)
            assert all(counts[k] == counts[k % (m//p)] for k in range(m))
    print("Small unit densities and uniform higher-power lifts checked.")
    factors = []
    for m in (8, 3, 5):
        units = [k for k in range(m) if gcd(k, m) == 1]
        counts = Counter(F(*t) % m for t in product(units, repeat=3))
        factors.append([Fraction(m*counts[k], len(units)**3) for k in range(m)])
    density = [prod(v[k % len(v)] for v in factors) for k in range(120)]
    assert sum(density) == 120
    assert all((x > 0) == (k % 4 == 3 and k % 3 != 1)
               for k, x in enumerate(density))
    print("Period 120 mean = 1. Minimum admissible density =", min(filter(bool, density)))
    return density


def dickman_check(density):
    # Test the finite inclusion-exclusion over distinct large primes.
    L = 6000
    ps = [d for d in range(7, L+1) if prime(d)]
    terms = {1: 1}
    rough_flag = [False]*(L+1)
    for p in ps:
        for n in range(p, L+1, p):
            rough_flag[n] = True
        new = {p*d: -s for d, s in terms.items() if p*d <= L}
        assert not (new.keys() & terms.keys())
        terms.update(new)
    direct = sum(density[n % 120] for n in range(1, L+1) if not rough_flag[n])
    expanded = 0
    for d, sign in terms.items():
        assert sum(density[(r*d) % 120] for r in range(120)) == 120
        expanded += sign*sum(density[r % 120] for r in range(d, L+1, d))
    assert direct == expanded
    print("Periodic weighted smooth-number sum through 6000 =", direct)
    print("Distinct large-prime products including one:", len(terms))


if __name__ == "__main__":
    assert __debug__
    lattice()
    dickman_check(local())
