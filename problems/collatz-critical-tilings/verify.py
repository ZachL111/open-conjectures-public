"""Finite checks for the ternary ball criterion and support argument. Python 3.9+."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product


def v(n, prime):
    assert n != 0
    e = 0
    while n % prime == 0:
        e += 1
        n //= prime
    return e


def differences(gaps):
    return [v((1 << g) - (1 << h), 3) for g, h in combinations(gaps, 2)]


def direct(w, modulus):
    c = t = 0
    for i, g in enumerate(w):
        t += g
        c = (c << g) + 3**i
    return c * pow(2, -t, modulus) % modulus, c, t


def next_counts(a, count, q):
    out = Counter()
    for g in a:
        u = pow(2, -g, q)
        for y, freq in count.items():
            out[(u * (1 + 3*y)) % q] += freq
    return out


def check_gaps(a, depth, cross):
    vs = differences(a)
    r = min(vs)
    balanced = r == max(vs)
    m = 3**(r + 1)
    fixed = [pow((1 << g) - 3, -1, m) for g in a]
    assert len(set(fixed)) == (3 if balanced else 2)
    parent = fixed[0] % (m // 3)
    assert all(x % (m // 3) == parent for x in fixed)
    prev = Counter({0: 1})
    for n in range(1, depth + 1):
        q = 3**n
        cur = next_counts(a, prev, q)
        assert sum(cur.values()) == q
        assert all(x % 3 for x in cur)
        reduced = Counter()
        for x, freq in cur.items():
            reduced[x % (q // 3)] += freq
        assert reduced == Counter({x: 3*f for x, f in prev.items()})
        if n <= cross:
            raw = Counter()
            for w in product(a, repeat=n):
                x, c, t = direct(w, q)
                delta = c - (x << t)
                assert delta % q == 0
                y = 7
                assert ((x << t) + q * (delta // q + y)) == c + q * y
                raw[x] += 1
            assert cur == raw
        if balanced:
            expected = 3**min(n, r)
            assert len(cur) == q // expected
            assert all(x % expected == parent % expected and f == expected
                       for x, f in cur.items())
        elif n > r:
            # Repeating the unique first digit retains a cylinder of count 3^r.
            single = next(x for x in fixed if fixed.count(x) == 1)
            g = a[fixed.index(single)]
            x = pow((1 << g) - 3, -1, q)
            assert cur[x] == 3**r
        prev = cur
    return balanced, len(cur), max(cur.values())


def main():
    totals = Counter()
    for a in combinations(range(1, 13), 3):
        balanced, _, _ = check_gaps(a, 7, 4)
        totals[balanced] += 1
    print("Triples through 12, depth 7:", sum(totals.values()))
    print("Ball triples:", totals[True], "other triples:", totals[False])
    for a in ((1, 2, 3), (1, 3, 5), (1, 3, 7), (2, 8, 14)):
        balanced, occ, top = check_gaps(a, 10, 5)
        print(a, "depth 10, ball:", balanced, "occupied:", occ, "max count:", top)
    trials = 0
    for a in range(1, 64):
        for G in range(a+1, 65):
            d = Fraction(1, 2**a-3)
            assert (2**a)*d == 1 + 3*d
            t = 1 + 3*d
            assert v(t.numerator, 2) - v(t.denominator, 2) == a < G
            assert Fraction(1, 2**G - 3) > 0
            trials += 1
    print("Leading-exponent checks:", trials)


if __name__ == "__main__":
    main()
