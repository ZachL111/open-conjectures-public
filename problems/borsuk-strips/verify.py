"""Exact arithmetic for the two-strip theorem. Python 3.10+, no imports outside stdlib."""
from fractions import Fraction as F
from math import comb


# d, side indices (0 denotes one label), stated total
ROWS = [
    (9, 0, 7, 88), (10, 0, 8, 155), (11, 9, 9, 295),
    (12, 9, 10, 564), (13, 6, 11, 1101), (14, 6, 8, 2031),
    (15, 6, 6, 3629), (16, 5, 6, 6412), (17, 5, 5, 11665),
    (18, 4, 5, 21794), (19, 4, 5, 41355), (20, 4, 4, 78827),
    (21, 3, 5, 155041), (22, 3, 5, 281281),
]


def add(*polys):
    out = [F(0)] * max(map(len, polys))
    for p in polys:
        for j, v in enumerate(p):
            out[j] += v
    return out


def mul(*polys):
    out = [F(1)]
    for p in polys:
        prev = out
        out = [F(0)] * (len(prev)+len(p)-1)
        for j, v in enumerate(p):
            for k, w in enumerate(prev):
                out[k+j] += v*w
    return out


def lower_coeff(poly, left, right):
    # Coefficients of (1+t)^n poly((left+right*t)/(1+t)).
    n = len(poly)-1
    values = [F(0)] * (n+1)
    for i, u in enumerate(poly):
        for j in range(i+1):
            v = u * comb(i, j) * left**(i-j) * right**j
            for k in range(n-i+1):
                values[j+k] += v * comb(n-i, k)
    return min(values)


def certify(u, w, l, r, depth=0):
    if lower_coeff(u, l, r) > 0 and lower_coeff(w, l, r) > 0:
        return 1, depth
    assert depth < 20
    c = (l+r)/2
    n, h = certify(u, w, l, c, depth+1)
    m, k = certify(u, w, c, r, depth+1)
    return n+m, max(h, k)


def polynomials(a, i, j):
    def rad(k):
        c = F(k, 2*(k+1)) if k else F(1, 2)
        return mul([1, 1], [c, -1])
    p, q = rad(i), rad(j)
    x = [0, 1]
    y = [0, 1, -a]
    u = add(mul(y, y), mul([a*a], p, q), mul([a*a-1], x, x, add(p, q)))
    v = [0, 2*a, -2]
    w = add(mul(u, u), mul([-1], v, v, p, q))
    assert len(u) == 5 and len(w) == 9
    return u, w


def side(m, k):
    if not k:
        return 1
    assert 3 <= k <= m
    q, r = divmod(m, k)
    return (k+1)**q * (r+1)


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    core = [1]
    for m in range(1, 21):
        one = 2**m if m < 6 else 2**(m-1)+2*m
        core.append(min([one] + [core[k]*core[m-k] for k in range(1, m)]))
    print(" d   i   j     core   side+  side-    total    intervals  depth")
    leaves = 0
    for d, i, j, goal in ROWS:
        m = d-2
        a = F(1, d)
        u, w = polynomials(a, i, j)
        n, h = certify(u, w, a, F(1, 3))
        p, q = side(m, i), side(m, j)
        total = 1+core[m]+p+q
        assert total == goal, (d, total)
        leaves += n
        print(f"{d:2} {i:3} {j:3} {core[m]:8} {p:7} {q:6} {total:8} {n:12} {h:6}")
    print(f"Strict positivity of both polynomials on {leaves} closed intervals.")


if __name__ == "__main__":
    main()
