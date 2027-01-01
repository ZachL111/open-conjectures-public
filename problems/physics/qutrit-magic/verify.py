#!/usr/bin/env python3
"""Exact verifier for the two-qutrit Schmidt-attainment certificate.

Usage: python3 verify.py [path/to/certificate.json]
Uses only Python's standard library. All coefficients are arbitrary-size integers.
"""
from collections import Counter, defaultdict
from itertools import product
from math import comb
from pathlib import Path
import json
import sys


def require(test, why):
    if not test:
        raise ValueError(why)


WORDS = list(product(range(3), repeat=4))
POWERS = [(a, b) for a in range(9) for b in range(9-a)]


def reflect(t):
    v = (1, 1, -1, -1)
    h = sum(x*y for x, y in zip(v, t))
    return tuple((x+h*y) % 3 for x, y in zip(t, v))


R = [WORDS.index(reflect(t)) for t in WORDS]
require(all(R[R[i]] == i for i in range(81)), 'reflection')


def weight(i, j, a, b):
    t = WORDS[i] + WORDS[j]
    m, n = t.count(0), t.count(1)
    if a > m:
        return 0
    return comb(m, a)*comb(m+n-a, b)


def read_rows(path):
    obj = json.loads(path.read_text(encoding="utf-8"))
    require(set(obj) == {f"{a},{b}" for a, b in POWERS}, "coefficient keys")
    rows = []
    for a, b in POWERS:
        den, terms = obj[f"{a},{b}"]
        require(type(den) is int and den > 0, 'denominator')
        for i, j, n in terms:
            require(all(type(t) is int for t in (i, j, n)), "integer entries")
            require(0 <= i < 81 and 0 <= j < 81 and n > 0, "term range")
            require(i != R[j], "term must vanish at identity")
        rows.append((den, terms))
    return rows


# Polynomial dictionaries use the exponent vector as key, encoded in base 9.
# Each of the three columns has total degree 8 in B_ij B_ji and det(X)^8.
# In B_ij alone column k has degree 4-count_k(i)+count_k(j), at most 8.
# Thus addition of keys has no carry in any multiplication below.
X = [[9**(r+3*c) for c in range(3)] for r in range(3)]


def adj(i, j):
    """Monomials of adj(X)[i,j], given as (positive, negative)."""
    r, s = (j+1) % 3, (j+2) % 3
    c, d = (i+1) % 3, (i+2) % 3
    return X[r][c]+X[s][d], X[r][d]+X[s][c]


def multiply(p, q):
    out = defaultdict(int)
    for k, n in p:
        for l, m in q:
            out[k+l] += n*m
    return tuple((k, n) for k, n in out.items() if n)


def det8():
    det = []
    for j in range(3):
        plus, minus = adj(j, 0)
        det.extend([(X[0][j]+plus, 1), (X[0][j]+minus, -1)])
    for _ in range(3):
        det = multiply(det, det)
    return det


def matrix_entries():
    """Compute B = adj(X)^tensor4 R X^tensor4 entry by entry.

    Intern exactly equal polynomials up to a recorded sign, to save time.
    """
    right = [[sum(X[x][y] for x, y in zip(u, t)) for u in WORDS]
             for t in WORDS]
    pool = {}
    result = []
    for row in WORDS:
        left = []
        for t in R:
            p = [(0, 1)]
            for x, y in zip(row, WORDS[t]):
                plus, minus = adj(x, y)
                p = multiply(p, [(plus, 1), (minus, -1)])
            left.append(p)
        line = []
        for column in right:
            coeff = defaultdict(int)
            for p, shift in zip(left, column):
                for k, n in p:
                    coeff[k+shift] += n
            poly = sorted((k, n) for k, n in coeff.items() if n)
            sign = -1 if poly and poly[0][1] < 0 else 1
            key = tuple((k, sign*n) for k, n in poly)
            line.append((sign, pool.setdefault(key, len(pool))))
        result.append(line)
    return result, list(pool)


def check_formula():
    # Expand h^4 - 2*h^2*p + 2*p^2 + 4*e*s^2 in the three amplitudes.
    # Here h=sum lambda_i^2, p=sum lambda_i^4. Base 9 suffices again.
    h = [(2*9**i, 1) for i in range(3)]
    p = [(4*9**i, 1) for i in range(3)]
    s = [(9**i, 1) for i in range(3)]
    e = [(2*(1+9+81), 1)]
    h2 = multiply(h, h)
    formula = Counter()
    for scale, poly in [(1, multiply(h2, h2)), (-2, multiply(h2, p)),
                        (2, multiply(p, p)), (4, multiply(e, multiply(s, s)))]:
        for k, n in poly:
            formula[k] += scale*n
    actual = Counter(sum(9**v for v in WORDS[i]+WORDS[R[i]]) for i in range(81))
    require({k: v for k, v in formula.items() if v} == dict(actual), "aligned formula")


def verify(rows):
    entries, pool = matrix_entries()
    groups = defaultdict(list)
    for i in range(81):
        for j in range(81):
            s, p = entries[i][j]
            t, q = entries[j][i]
            groups[min(p, q), max(p, q)].append((i, j, s*t))
    # Each identity is constant*det(X)^8 = sum_ij factor_ij B_ij B_ji.
    constant, factors = [], []
    for (a, b), (den, terms) in zip(POWERS, rows):
        c = den*sum(weight(i, R[i], a, b) for i in range(81))
        f = [[den*weight(i, j, a, b) for j in range(81)] for i in range(81)]
        for i, j, n in terms:
            f[i][j] += n
        for power, i, scale in [((8, 0), 0, 1), ((0, 8), 80, 2)]:
            if (a, b) == power:
                c -= scale*den
                f[i][i] -= scale*den
        constant.append(c)
        factors.append(f)
    determinant = det8()
    diff = [defaultdict(int, {k: n*c for k, n in determinant}) for c in constant]
    monomials = set(k for k, _ in determinant)
    for (p, q), group in groups.items():
        prod = multiply(pool[p], pool[q])
        monomials.update(k for k, _ in prod)
        for f, residual in zip(factors, diff):
            scale = sum(sign*f[i][j] for i, j, sign in group)
            if scale:
                for k, n in prod:
                    residual[k] -= n*scale
    for power, residual in zip(POWERS, diff):
        require(not any(residual.values()), f"nonzero coefficient at {power}")
    print(f"Verified {len(rows)} polynomial identities over {len(monomials)} monomials.")
    print(f"Checked {sum(len(t) for _, t in rows)} positive rational terms.")
    print("Verified the aligned formula and both endpoint remainders.")


if __name__ == "__main__":
    check_formula()
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name('certificate.json')
    verify(read_rows(path))
