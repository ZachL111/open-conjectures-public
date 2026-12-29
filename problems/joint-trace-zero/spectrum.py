#!/usr/bin/env python3
"""Check the joint trace-zero Littlewood norm by exact finite group arithmetic.

Run with Python 3.9+ and the standard library. No character table is used.
For G = PGL_2(F_q), let A and B be unnormalized convolution by the split
and nonsplit involutions. On G^r the desired operator is A^tensor r + B^tensor r.
Its support is in the subgroup H of equal determinant square classes. On
each right coset of H the operator is a copy of regular convolution on H.

The sum of absolute eigenvalues divided by the group order is therefore
the same on H and on G^r. For a central function it is the Littlewood norm,
since an irreducible of dimension d occurs d times in the regular module.
The computation below uses only matrices over F_q, integers and fractions.
"""

from collections import Counter
from fractions import Fraction
from itertools import product


def check(condition, message):
    if not condition:
        raise ArithmeticError(message)


def class_operators(q):
    """Enumerate G and compress the two operators to conjugacy classes."""
    def normalize(g):
        scale = pow(next(x for x in g if x % q), -1, q)
        return tuple(x * scale % q for x in g)

    def det(g):
        a, b, c, d = g
        return (a*d - b*c) % q

    def multiply(g, h):
        a, b, c, d = g
        u, v, w, z = h
        return normalize((a*u+b*w, a*v+b*z, c*u+d*w, c*v+d*z))

    def inverse(g):
        a, b, c, d = g
        return normalize((d, -b, -c, a))

    identity = (1, 0, 0, 1)
    group = sorted({normalize(g) for g in product(range(q), repeat=4) if det(g)})
    check(len(group) == q*(q*q-1), "projective group order")
    inverses = {g: inverse(g) for g in group}
    squares = {a*a % q for a in range(1, q)}
    split, nonsplit = [], []
    for g in group:
        if g != identity and multiply(g, g) == identity:
            check((g[0] + g[3]) % q == 0, "involution with nonzero trace")
            target = split if -det(g) % q in squares else nonsplit
            target.append(g)
        else:
            check((g[0] + g[3]) % q != 0, "missed trace-zero element")

    classes = {}
    representatives = []
    for g in [identity] + group:
        if g not in classes:
            i = len(representatives)
            representatives.append(g)
            for h in group:
                classes[multiply(multiply(h, g), inverses[h])] = i
    check(len(classes) == len(group), "conjugacy classes")

    def compress(elements):
        # Every summand is an involution, so its inverse equals itself.
        matrix = []
        for g in representatives:
            row = [0] * len(representatives)
            for h in elements:
                row[classes[multiply(h, g)]] += 1
            matrix.append(row)
        return matrix

    return len(group), compress(split), compress(nonsplit)


def integer_spectrum(matrix):
    """Find all distinct roots of the characteristic polynomial exactly."""
    n = len(matrix)
    eye = [[int(i == j) for j in range(n)] for i in range(n)]
    aux = eye
    coefficients = [1]
    # Faddeev-LeVerrier recurrence for det(tI - matrix).
    for k in range(1, n+1):
        cols = list(zip(*aux))
        aux = [[sum(x*y for x, y in zip(row, col)) for col in cols]
               for row in matrix]
        c, rem = divmod(-sum(aux[i][i] for i in range(n)), k)
        check(rem == 0, "nonintegral characteristic coefficient")
        coefficients.append(c)
        for i in range(n):
            aux[i][i] += c

    # Try all integer roots in the row-sum bound and verify complete
    # factorization. An unexpected nonintegral root would stop the check.
    bound = max(map(sum, matrix))
    roots = []
    for t in range(-bound, bound+1):
        while len(coefficients) > 1:
            quotient = [coefficients[0]]
            for c in coefficients[1:]:
                quotient.append(c + t*quotient[-1])
            if quotient.pop() != 0:
                break
            coefficients = quotient
            if not roots or roots[-1] != t:
                roots.append(t)
    check(coefficients == [1], "characteristic polynomial did not split")
    return roots


def project(matrix, spectrum, root, v):
    """Apply the Lagrange spectral projector at root to a class function."""
    denom = 1
    for other in spectrum:
        if other != root:
            v = [sum(x*y for x, y in zip(row, v)) - other*z
                 for row, z in zip(matrix, v)]
            denom *= root - other
    return [Fraction(x, denom) for x in v]


def joint_spectrum(order, a, b):
    # Central convolution commutes with translations. Any spectral projector
    # killing delta_e kills every translate, so the compressed spectrum is
    # complete. The trace is |G| times the projector's identity entry.
    sa, sb = integer_spectrum(a), integer_spectrum(b)
    delta = [1] + [0] * (len(a)-1)
    counts = Counter()
    for u in sa:
        v = project(a, sa, u, delta)
        for w in sb:
            mult = order * project(b, sb, w, v)[0]
            check(mult.denominator == 1 and mult >= 0, "joint multiplicity")
            if mult:
                counts[u, w] = int(mult)
    check(sum(counts.values()) == order, "total multiplicity")
    return counts


def verify(q, ranks):
    order, a, b = class_operators(q)
    base = joint_spectrum(order, a, b)
    powers = Counter({(1, 1): 1})
    for r in range(1, ranks+1):
        nxt = Counter()
        for (u, v), n in powers.items():
            for (s, t), m in base.items():
                nxt[u*s, v*t] += n*m
        powers = nxt
        check(sum(powers.values()) == order**r, "tensor multiplicity")
        norm = Fraction(sum(abs(u+v)*n for (u, v), n in powers.items()), order**r)
        predicted = Fraction(q+1, 2)**r + Fraction(q*q+3, 2*(q+1))**r - 1
        check(norm == predicted, f"norm mismatch for q={q}, r={r}")
        # Count both determinant types by actual class sizes.
        density = Fraction(sum(a[0])**r + sum(b[0])**r, order**r // 2**(r-1))
        expected = (Fraction(1, q-1)**r + Fraction(1, q+1)**r) / 2
        check(density == expected, f"density mismatch for q={q}, r={r}")
        print(f"q={q:2d}  r={r}  density={density}  norm={norm}")


if __name__ == "__main__":
    for prime in (3, 5, 7, 11, 13):
        verify(prime, 6)
    print("All 30 density and norm comparisons passed exactly.")
