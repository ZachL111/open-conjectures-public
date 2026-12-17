"""Exact arithmetic checks on the polynomial-content lemma. Python 3.9+."""
from itertools import product
from functools import lru_cache
from math import gcd, prod

if not __debug__:
    raise RuntimeError("Assertions must be enabled")


def valuation(z, q):
    assert z
    v = 0
    while z % q == 0:
        v += 1
        z //= q
    return v


def affine(f, r, w):
    """Coefficients of f(r+wZ) by Horner's rule."""
    a = [f[-1]]
    for c in reversed(f[:-1]):
        a = [r*x+w*y for x, y in zip(a+[0], [0]+a)]
        a[0] += c
    return a


def evaluate(f, z):
    total = 0
    for c in reversed(f):
        total = total*z + c
    return total


def content(f, r, q, j):
    return valuation(gcd(*affine(f, r, q**j)), q)


def forests(f, primes, depth):
    nodes = tight = deaths = 0
    m = len(f)-1
    assert gcd(*f) == 1 and m > 0 and f[-1]
    for q in primes:
        prev_c, prev_e = [0], [m]
        for j in range(1, depth+1):
            scale = q**j
            c = [content(f, r, q, j) for r in range(scale)]
            e = [x-prev_c[r % len(prev_c)] for r, x in enumerate(c)]
            assert min(e) >= 0 and sum(e) <= m
            tight += sum(e) == m
            for r, z in enumerate(prev_e):
                weight = sum(e[r::len(prev_e)])
                assert weight <= z
                deaths += weight < z
            for r, weight in enumerate(e):
                if weight:
                    assert content(f, r-scale, q, j) == c[r]
                    assert content(f, r+3*scale, q, j) == c[r]
            nodes += scale
            prev_c, prev_e = c, e
    return nodes, tight, deaths


def draw_tests(f, H=4096, primes=(2, 3, 5, 7)):
    m = len(f)-1
    point_cases = labels_seen = crt_checks = exact_mass = 0

    @lru_cache(None)
    def tail(q, h, j):
        return content(f, h, q, j) - content(f, h, q, j-1)

    for h in range(1, H+1):
        n = abs(evaluate(f, h))
        if n*n < H**m:
            continue
        factors = [(q, valuation(n, q)) for q in primes if n % q == 0]
        if prod(q**a for q, a in factors) != n:
            continue
        options = []
        for q, a in factors:
            e = [tail(q, h, j) for j in range(1, a+2)]
            assert sum(e) == a and e[-1] == 0
            assert all(v >= w >= 0 for v, w in zip(e, e[1:]))
            options.append([q**max([0]+[j for j, e_j in enumerate(e, 1)
                                        if e_j >= label])
                            for label in range(1, m+1)])
        draws = [prod(d) for d in product(*options)]
        assert all(n % s == 0 for s in draws)
        assert prod(draws)**m == n**len(draws)
        high = sum(s**4 >= H for s in draws)
        assert n**(4*high) >= H**len(draws)
        sub = 0
        for exps in product(*(range(a+1) for _, a in factors)):
            powers = [(q, j) for (q, a), j in zip(factors, exps) if j]
            s = prod(q**j for q, j in powers)
            if s**4 < H or s*s > H:
                continue
            hits = sum(t % s == 0 for t in draws)
            weights = [prod(tail(q, z % (q**j), j) for q, j in powers)
                       for z in range(s)]
            den = m**len(powers)
            assert hits*den == len(draws)*weights[h % s]
            assert sum(weights) <= den
            exact_mass += sum(weights) == den
            sub += hits
            crt_checks += 1
        assert sub >= high
        point_cases += 1
        labels_seen += len(draws)
    return point_cases, labels_seen, crt_checks, exact_mass


def main():
    family = [f+(1,) for m in range(1, 5)
              for f in product(range(-1, 2), repeat=m)]
    for q in [2, 3, 5, 7]:
        for m in (2, 3, 5, 8):
            family.append(tuple(affine((0,)*m+(1,), -q, 1)))
            family.append((1,)+(0,)*(m-1)+(q,))
        family.extend(((q**5, 0, 1), (q, q, 1), (0, q**4, 1),
                       (1, 1, q), (q**3, 0, q**2, 1)))
    node_counts = [forests(f, [2, 3, 5, 7], 4) for f in family]
    print("degree 1 to 8", len(family), "polynomials; nodes, full levels, losses",
          *(sum(column) for column in zip(*node_counts)))
    draw_family = family[:120] + [f for f in family[120:] if len(f) <= 6]
    draws = [draw_tests(f) for f in draw_family]
    print("draw polynomials", len(draw_family), "smooth values, label tuples, CRT tests, full periods",
          *(sum(column) for column in zip(*draws)))


if __name__ == "__main__":
    main()
