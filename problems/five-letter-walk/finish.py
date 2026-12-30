#!/usr/bin/env python3
"""Check the centered slopes and finish every box emitted by prefix.cpp."""

from collections import Counter
from functools import lru_cache
from math import isqrt
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Run the verifier with Python assertions enabled.")

L, B, E, D = 133, 1000, 102, 6
word = tuple(map(int, Path(__file__).with_name("word.txt").read_text().strip()))
assert len(word) == L
assert word[0] == word[-1] == 0 and set(word) == set(range(5))
assert all(x != y for x, y in zip(word, word[1:]))


def sub(p, q):
    return tuple(x - y for x, y in zip(p, q))


def add(p, q):
    return tuple(x + y for x, y in zip(p, q))


def mul(p, c):
    return tuple(x * c for x in p)


def rot(p, s):
    return p[-s:] + p[:-s]


def dot(p, q):
    return sum(x * y for x, y in zip(p, q))


def square(p):
    return dot(p, p)


def root(n):
    """Ceiling of the nonnegative square root."""
    return isqrt(n - 1) + 1 if n else 0


P = [(0,) * 5]
for a in word:
    P.append(add(P[-1], rot((1, 0, 0, 0, 0), a)))
M = tuple(rot(P[-1], i) for i in range(5))  # columns


def inflate(p):
    return tuple(sum(p[i] * M[i][j] for i in range(5)) for j in range(5))


@lru_cache(None)
def radius(l, r):
    """1000 times a bound for deviation from the endpoint chord."""
    width = r - l
    chord = sub(P[r], P[l])
    height = max(
        square(sub(mul(sub(P[i], P[l]), width), mul(chord, i - l)))
        for i in range(l, r + 1)
    )
    return E + (root(height * B * B) + width - 1) // width


def constants():
    a, b, c = [dot(M[0], v) for v in M[:3]]
    # The two different squared singular values off the diagonal direction
    # are (2a-b-c +/- sqrt(5)*(b-c))/2.
    assert 2 * a - b - c - 2 * 46**2 > root(5 * (b - c)**2)
    assert 2 * 48**2 - 2 * a + b + c > root(5 * (b - c)**2)
    assert radius(0, L) <= 46 * E

    # If one time gap is at most 1/L, its centered slope exceeds 0.540.
    # Below 1/L^2 it beats 1+2*(E/B)/(1-L^(-2)).
    assert 72 * L**2 > 540 * 48**2
    assert 72 * L**3 * (L**2 - 1) > 48**3 * (B * (L**2 - 1) + 2 * E * L**2)
    assert 72 * L**2 > 550 * 48**2
    assert 72 * L**3 * (L**2 - 1) > 48**3 * (1010 * (L**2 - 1) + 2 * E * L**2)
    assert (B + 2*E)*48**3 < 60 * L**3 and 100 * 46**3 > L**3
    print("Counts", P[-1], "Gram entries", (a, b, c), "whole radius", radius(0, L))


@lru_cache(None)
def step(l, r, z, b):
    if z:
        return inflate(step(l, r, z - 1, b))
    return rot(sub(P[r], P[l]), b)


def arc(u, p, v, q, l, r, z, b):
    return (u, p, v, q, l, r, z, b, radius(l, r) * 48**z)


def expand(a):
    u, p, v, q, l, r, z, b, _ = a
    return arc(L * u, inflate(p), L * v, inflate(q), l, r, z + 1, b)


def split(a):
    u, p, v, q, l, r, z, b, _ = a
    if r == l + 1:
        b = (b + word[l]) % 5
        l, r, z = 0, L, z - 1
    assert z >= 0
    m = (l + r) // 2
    t = u + (m - l) * L**z
    y = add(p, step(l, m, z, b))
    return arc(u, p, t, y, l, m, z, b), arc(t, y, v, q, m, r, z, b)


def single(a):
    return a[5] == a[4] + 1 and a[6] == 0


span_counts = Counter()


def span(a, b, d):
    """Prove the lower bound 0.072 for time gaps between 1 and L."""
    if b[2] - a[0] < L**d or b[0] - a[2] > L**(d + 1):
        return
    span_counts[d] += 1
    v = sub(add(b[1], b[3]), add(a[1], a[3]))
    q = sub(mul(v, 5), (sum(v),) * 5)
    norm = root(square(q))
    if all(
        B * L**d * dot(q, sub(b[j + 1], a[i + 1]))
        > norm * ((a[8] + b[8]) * L**d + 72 * 48**d * (b[j] - a[i]))
        for i in (0, 2) for j in (0, 2)
    ):
        return

    choose_a = a[2] - a[0] >= b[2] - b[0]
    if single(a if choose_a else b):
        a, b, d = expand(a), expand(b), d + 1
    if choose_a:
        for x in split(a):
            span(x, b, d)
    else:
        for x in split(b):
            span(a, x, d)


def all_spans():
    for shift in (1, 2, 3, 4):
        p = (0,) * 5
        units = []
        for j, a in enumerate(word + tuple((x + shift) % 5 for x in word)):
            q = add(p, rot((1, 0, 0, 0, 0), a))
            units.append(arc(j, p, j + 1, q, 0, 1, 0, a))
            p = q
        for i in range(L):
            for j in range(i, min(2 * L, i + L + 2)):
                span(units[i], units[j], 0)
    print("Slope boxes by depth", sorted(span_counts.items()))


triple_counts = Counter()


def check(a, b, c, d):
    """Continue the eight-corner test with arbitrary-precision integers."""
    triple_counts[d] += 1
    x = b[0] + b[2] - a[0] - a[2]
    y = c[0] + c[2] - b[0] - b[2]
    av = add(a[1], a[3])
    bv = add(b[1], b[3])
    cv = add(c[1], c[3])
    f = sub(mul(sub(bv, av), y), mul(sub(cv, bv), x))
    scale = max(map(abs, f))
    if scale:
        q = tuple((u * 8192) // scale for u in f)
        av = (dot(q, a[1]), dot(q, a[3]))
        bv = (dot(q, b[1]), dot(q, b[3]))
        cv = (dot(q, c[1]), dot(q, c[3]))
        h = root(square(q))
        r = h * (a[8] + b[8])
        s = h * (b[8] + c[8])
        margin = min(
            (B * (bv[j] - av[i]) - r) * (c[2 * k] - b[2 * j])
            + (B * (bv[j] - cv[k]) - s) * (b[2 * j] - a[2 * i])
            for i in (0, 1) for j in (0, 1) for k in (0, 1)
        )
        if margin > 0:
            # Exact additional check on every separated box.
            assert margin * 4 * 10**22 > B * h * L**2 * (48 * L)**d
            return
    boxes = [a, b, c]
    m = max(
        range(3),
        key=lambda j: ((boxes[j][2] - boxes[j][0])**4) * (y, x + y, x)[j]**5
    )
    if single(boxes[m]):
        boxes, d = list(map(expand, boxes)), d + 1
    for part in split(boxes[m]):
        boxes[m] = part
        check(*boxes, d)


def finish(stream):
    count = 0
    for line in stream:
        if line.startswith("END "):
            assert line.strip() == "END " + str(count)
            assert not stream.read().strip()
            print("Continued boxes by depth", sorted(triple_counts.items()))
            print("All", count, "residual boxes separated")
            return
        row = list(map(int, line.split()))
        assert len(row) == 48
        boxes = []
        for j in (0, 16, 32):
            u, p = row[j], tuple(row[j + 1:j + 6])
            v, q = row[j + 6], tuple(row[j + 7:j + 12])
            l, r, z, b = row[j + 12:j + 16]
            assert 0 <= l < r <= L and 0 <= z <= D and 0 <= b < 5
            assert sum(p) == u and sum(q) == v and L**z * (r - l) == v - u
            assert step(l, r, z, b) == sub(q, p)
            boxes.append(arc(u, p, v, q, l, r, z, b))
        check(*boxes, D)
        count += 1
    raise ValueError("Incomplete C++ output. Missing END line.")


if __name__ == "__main__":
    constants()
    all_spans()
    finish(sys.stdin)
