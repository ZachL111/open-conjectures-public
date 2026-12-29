#!/usr/bin/env python3
"""Finite consistency checks for the cuspidal local-agreement calculations.

Run with Python 3.9+ and no third-party packages. All comparisons use integers
or exact fractions. Each reported fraction is a *disagreement* proportion.

The program checks specific finite groups, never a sample of primes. It does
not check the Lean project or its interpretation, prove equidistribution,
or replace the arguments for compact groups, Galois groups, or automorphic
representations. In particular, a finite diagonal grid has finite projective
image. Its purpose is to check the extremal mechanism in a discrete model.
"""

from collections import Counter
from fractions import Fraction
from itertools import permutations, product
from math import isqrt


def require(test, *details):
    """Keep all checks enabled under python -O."""
    if not test:
        raise AssertionError(details)


def is_prime(n):
    return n >= 2 and all(n % j for j in range(2, isqrt(n) + 1))


def phase_spectrum(perm, phases, m):
    """Eigenvalue exponents for e_j -> exp(2 pi i phases[j]/m) e_perm[j].

    Cycle lengths in the examples divide the matrix size n. Return a sorted
    multiset of exponents modulo mn. A cycle of length d with phase sum a
    contributes all d roots of T^d = exp(2 pi i a/m).
    """
    n = len(perm)
    seen = set()
    spectrum = []
    for i in range(n):
        if i in seen:
            continue
        a, d, j = 0, 0, i
        while j not in seen:
            seen.add(j)
            a += phases[j]
            d += 1
            j = perm[j]
        require(j == i and n % d == 0, "invalid cycle", perm, d)
        spectrum.extend((a % m + k * m) * (n // d) for k in range(d))
    return sorted(spectrum)


def rotate(spec, modulus, shift):
    return sorted((j + shift) % modulus for j in spec)


def schrodinger(n, p):
    """Compare U and U times an independent order-p scalar.

    U e_j = zeta_n^(z+yj) e_(j+x), with x,y,z modulo n. We omit z because
    it multiplies both spectra by the same scalar. For the k-th trace the
    cyclic shift must close, then the sum over j is a geometric series of
    ratio zeta_n^(yk). If nonzero the common phase is
    zeta_n^(kz+xy k(k-1)/2), so disagreement only tests the twist phase.
    Newton identities identify equality of the first n traces of powers
    with equality of the two characteristic polynomials. We also compare
    spectra by cycle decomposition, independently of the power calculation.
    """
    require(is_prime(p), "prime twist required")
    count_trace = count_local = 0
    modulus = n * n * p
    for x in range(n):
        perm = [(j + x) % n for j in range(n)]
        for y in range(n):
            spec = [p * a for a in phase_spectrum(perm, [y * j for j in range(n)], n)]
            survives = [(k * x) % n == 0 and (k * y) % n == 0
                        for k in range(1, n + 1)]
            for a in range(p):
                different = [live and (a * k) % p != 0
                             for k, live in enumerate(survives, 1)]
                by_spectrum = spec != rotate(spec, modulus, a * n * n)
                require(any(different) == by_spectrum, "Newton", n, p, x, y, a)
                count_trace += different[0]
                count_local += by_spectrum
    total = n * n * p
    p_part = 1
    while n % (p * p_part) == 0:
        p_part *= p
    observed = (Fraction(count_trace, total), Fraction(count_local, total))
    target = (Fraction(p - 1, p * n * n), Fraction(p - 1, p * p_part**2))
    require(observed == target, "Schrodinger", n, p, observed, target)
    return total, observed


def torus_grid(p, m):
    """Enumerate (mu_m^p semidirect C_p) x C_p on a p-dimensional space.

    The first C_p permutes coordinates cyclically. The second supplies a
    scalar twist. Equal diagonal histograms give equal spectra at shift zero.
    At nonzero shift, the unique p-cycle depends only on the sum of phases.
    Cache those spectra while counting every vector with its multiplicity.
    m and p are distinct primes. A sum of p m-th roots cannot vanish,
    by the minimal polynomial 1+T+...+T^(m-1).
    """
    require(is_prime(m) and is_prime(p) and p != m, "grid primes")
    vectors = Counter()
    sums = Counter()
    for vec in product(range(m), repeat=p):
        vectors[tuple(sorted(vec))] += 1
        sums[sum(vec) % m] += 1
    mismatch = trace = checked = 0
    for x in range(p):
        perm = [(i + x) % p for i in range(p)]
        blocks = vectors if x == 0 else sums
        for key, multiplicity in blocks.items():
            phases = key if x == 0 else (key,) + (0,) * (p - 1)
            spectrum = phase_spectrum(perm, phases, m)
            for a in range(p):
                changed = spectrum != rotate(spectrum, m * p, m * a)
                trace_changed = x == 0 and a != 0
                require(changed == trace_changed, "grid", p, m, x, key, a)
                checked += multiplicity
                mismatch += multiplicity * changed
                trace += multiplicity * trace_changed
    proportion = Fraction(mismatch, checked)
    require(checked == m**p * p**2 and mismatch == trace, "grid count", p, m)
    require(proportion == Fraction(p - 1, p**2), "grid proportion", p, m)
    return checked, proportion


def compose(a, b):
    return tuple(a[i] for i in b)


def inverse(a):
    return tuple(a.index(i) for i in range(len(a)))


def powers(a, n):
    g = tuple(range(len(a)))
    for _ in range(n):
        g = compose(g, a)
        yield g


def symmetric_examples():
    """Use the standard representation, deleting the constant line.

    For S3 and A4 compare it with a twist by an independent scalar of
    order 2 and 3 respectively. For S4 twist by the permutation sign.
    """
    for name, n, twist_order, expected in [
        ("S3 x C2", 3, 2, Fraction(1, 4)),
        ("A4 x C3", 4, 3, Fraction(2, 9)),
        ("S4 sign", 4, 1, Fraction(1, 2)),
    ]:
        total = trace = local = norm = order = 0
        for g in permutations(range(n)):
            parity = sum(g[i] > g[j] for i in range(n) for j in range(i)) % 2
            if name.startswith("A4") and parity:
                continue
            chars = [sum(i == j for i, j in enumerate(h)) - 1
                     for h in powers(g, n - 1)]
            norm += chars[0]**2
            order += 1
            for a in range(twist_order):
                phase, period = (a, twist_order) if twist_order > 1 else (parity, 2)
                changed = [value != 0 and k * phase % period != 0
                           for k, value in enumerate(chars, 1)]
                total += 1
                trace += changed[0]
                local += any(changed)
        require(norm == order, "standard character norm", name)
        require(Fraction(trace, total) == Fraction(local, total) == expected, name)
        print(f"{name}: {total} elements, trace = local = {expected}")


# Exact arithmetic in Z[t], t = (-1 + sqrt(-7))/2, t^2 = -t-2.
def mul(x, y):
    a, b = x
    c, d = y
    return a * c - 2 * b * d, a * d + b * c - b * d


def conjugate(x):
    return x[0] - x[1], -x[1]


def add_pairs(terms):
    a = b = 0
    for c, d in terms:
        a += c
        b += d
    return a, b


def simple_group_168():
    """Build GL(3,2), isomorphic to PSL(2,7), by its action on eight vectors.

    Check all six candidate irreducible character rows, with classes built
    independently. The test checks more than row orthogonality. A central
    function chi with chi(1)=d and chi*chi=(|G|/d) chi has irreducible
    coefficients either zero or degree/d. Scaling each candidate by d/|G|
    thus gives a central idempotent. Orthogonality makes the six nonzero
    supports disjoint on the set of six irreducibles. Each candidate must
    be a single irreducible character, since its norm is one and its
    identity value is positive. The two degree-3 rows are the
    pair used in Martin and Walji, arXiv:1607.07586.
    """
    group = []
    for a, b, c in permutations(range(1, 8), 3):
        g = (0, a, b, a ^ b, c, a ^ c, b ^ c, a ^ b ^ c)
        if len(set(g)) == 8:
            group.append(g)
    require(len(group) == 168, "GL(3,2) size")
    identity = tuple(range(8))
    inv = {g: inverse(g) for g in group}
    classes = []
    left = set(group)
    while left:
        g = min(left)
        orbit = {compose(compose(h, g), inv[h]) for h in group}
        require(orbit <= left, "conjugacy")
        left -= orbit
        order = next(k for k, v in enumerate(powers(g, 168), 1) if v == identity)
        classes.append((order, orbit))
    classes.sort(key=lambda c: c[0])
    require([(k, len(o)) for k, o in classes] ==
            [(1, 1), (2, 21), (3, 56), (4, 42), (7, 24), (7, 24)], "classes")
    position = {g: j for j, (_, orbit) in enumerate(classes) for g in orbit}
    t = (0, 1)
    rows = [
        [1, 1, 1, 1, 1, 1],
        [3, -1, 0, 1, t, conjugate(t)],
        [3, -1, 0, 1, conjugate(t), t],
        [6, 2, 0, 0, -1, -1],
        [7, -1, 1, -1, 0, 0],
        [8, 0, -1, 0, 1, 1],
    ]
    rows = [[(x, 0) if isinstance(x, int) else x for x in r] for r in rows]
    for i, row in enumerate(rows):
        d = row[0][0]
        for j, other in enumerate(rows):
            ip = add_pairs(mul(row[position[g]], conjugate(other[position[g]]))
                           for g in group)
            require(ip == (168 * (i == j), 0), "orthogonality", i, j)
        for h in group:
            convolution = add_pairs(
                mul(row[position[g]], row[position[compose(inv[g], h)]]) for g in group)
            require(convolution == mul((168 // d, 0), row[position[h]]),
                    "central convolution", i, h)
    trace = local = 0
    for g in group:
        changed = [rows[1][position[h]] != rows[2][position[h]]
                   for h in powers(g, 3)]
        trace += changed[0]
        local += any(changed)
    require(trace == local == 48, "PSL(2,7) degree-three pair")
    print("PSL(2,7): six rows validated, 168 elements, trace = local = 2/7")


def mixed_examples():
    """Direct spectra for the representations of degree 2*u*w.

    Exponents are taken modulo a common denominator. Every central
    Heisenberg coordinate can be omitted because it is the same on both
    sides. The involution acts by interchanging the two line coordinates.
    """
    from math import lcm

    def heis(d, modulus):
        return [[e * (modulus // (d*d)) for e in
                 phase_spectrum([(j+x) % d for j in range(d)],
                                [j*y for j in range(d)], d)]
                for x in range(d) for y in range(d)]

    for u, q, w in [(1, 3, 3), (1, 5, 5), (2, 3, 3), (1, 7, 7),
                    (1, 3, 9), (2, 5, 5), (4, 3, 3), (2, 3, 9),
                    (4, 5, 5), (1, 7, 49)]:
        n = 2*u*w
        modulus = lcm(4*q, u*u, w*w)
        pairs = []
        for i, j, t, flip in product(range(2), range(2), range(q), range(2)):
            perm = [flip, 1-flip]
            def dihedral(sign):
                exps = [q*i + sign*2*t, q*j - sign*2*t]
                return [e*(modulus//(4*q)) for e in phase_spectrum(perm, exps, 2*q)]
            A, B = dihedral(1), dihedral(-1)
            require((A != B) == (not flip and i != j and t != 0), i, j, t, flip)
            pairs.append((A,B))
        checked = changed = 0
        for U, W in product(heis(u,modulus), heis(w,modulus)):
            tensor = [(e+f) % modulus for e in U for f in W]
            def full(L):
                return sorted((a+b) % modulus for a in L for b in tensor)
            for A, B in pairs:
                mismatch = full(A) != full(B)
                require(mismatch == (A != B and len(set(tensor)) == 1), n, U, W, A, B)
                changed += mismatch
                checked += 1
        ratio = Fraction(changed,checked)
        require(checked == 8*q*u*u*w*w and ratio == Fraction(q-1,q*n*n), n)
        print(f"Mixed n={n}, q={q}: {checked:,} cases modulo common phases, local {ratio}")



def main():
    cases = elements = 0
    for n in [*range(2, 33), 36, 40, 49, 64, 75, 81]:
        for p in range(2, n + 1):
            if is_prime(p) and (n % p == 0 or p == 2):
                total, (trace, local) = schrodinger(n, p)
                cases += 1
                elements += total
                print(f"Schrodinger n={n:2}, p={p:2}: trace {trace}, local {local}")
    print(f"Checked {cases} (n,p) cases and {elements:,} (x,y,twist) triples.")
    mixed_examples()
    symmetric_examples()
    simple_group_168()
    for p, m in [(2, 101), (3, 41), (5, 11), (7, 5), (11, 3)]:
        total, mismatch = torus_grid(p, m)
        print(f"Torus grid p={p}, m={m}: {total:,} elements, trace = local = {mismatch}")
    print("All finite consistency checks passed.")


if __name__ == "__main__":
    main()
