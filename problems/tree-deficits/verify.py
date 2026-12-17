#!/usr/bin/env python3
"""Exact finite checks for Universal laws for independent sets in subcubic trees.

Run with python3 -I verify.py.  No third-party packages or network calls.
"""

from fractions import Fraction
from itertools import product, zip_longest
from math import ceil


def build(c, q):
    """Return the oriented tree on matching pairs and the expanded tree."""
    k = len(c) - 1
    assert c[0] == 1 and min(c) > 0 and q >= max(c) / min(c)
    pairs = []
    arrows = []

    def vertex():
        v = len(pairs)
        pairs.append([])
        return v

    def attach(v, count, inward=False):
        if count == 1:
            return
        w = vertex()
        arrows.append((w, v) if inward else (v, w))
        if count == 2:
            return
        if count % 2:
            attach(w, 2, inward)
            attach(w, (count - 1) // 2, inward)
        else:
            attach(w, count - 1, inward)

    path = [vertex() for _ in range(k)]
    arrows.extend(zip(path, path[1:]))
    for i, y in enumerate(path):
        x = vertex()
        arrows.append((x, y))
        attach(x, q**2, True)
        attach(x, q**2, True)
        attach(x, q**2)
        attach(y, ceil(q * c[i + 1] / c[i]))

    tree = [[] for _ in range(2 * len(pairs))]

    def edge(u, v):
        tree[u].append(v)
        tree[v].append(u)

    for v in range(len(pairs)):
        edge(2 * v, 2 * v + 1)
    for u, v in arrows:
        pairs[u].append((v, True))
        pairs[v].append((u, False))
        edge(2 * u, 2 * v + 1)
    assert len(arrows) == len(pairs) - 1
    assert max(map(len, tree)) <= 3
    assert len(tree) <= 2 * k * (2 + 24 * (q - 1).bit_length())
    return pairs, tree


def multiply(a, b, k):
    """Convolution through index k."""
    c = [0] * min(k + 1, len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b[:len(c) - i]):
            c[i + j] += ai * bj
    return c


def expanded(tree, k, activity=None):
    """Binary include/exclude DP on the ordinary tree, ignoring the matching.

    Each polynomial is a pair (degree, coefficients in descending order).
    Only k+1 leading entries are needed. Optionally evaluate the full
    polynomial separately at an integer activity for the tail mass.
    """
    def add(a, b):
        d = max(a[0], b[0])
        c = [0] * (min(k, d) + 1)
        for degree, coeff in (a, b):
            shift = d - degree
            if shift <= k:
                for j, value in enumerate(coeff[:k + 1 - shift]):
                    c[j + shift] += value
        return d, c

    def mul(a, b):
        return a[0] + b[0], multiply(a[1], b[1], k)

    parent = {0: None}
    order = [0]
    for v in order:
        for u in tree[v]:
            if u != parent[v]:
                assert u not in parent
                parent[u] = v
                order.append(u)
    assert len(order) == len(tree)
    table = {}
    for v in reversed(order):
        included, excluded = (1, [1]), (0, [1])
        inc, exc = activity, 1
        for u in tree[v]:
            if u != parent[v]:
                take, skip, a, b = table.pop(u)
                included = mul(included, skip)
                excluded = mul(excluded, add(take, skip))
                if activity is not None:
                    inc *= b
                    exc *= a + b
        table[v] = included, excluded, inc, exc
    degree, coeff = add(included, excluded)
    assert 2 * degree == len(tree)
    return coeff, None if activity is None else inc + exc


def condensed(pairs, k):
    """Independent recurrence with three states, indexed by vacancy count."""
    def visit(v, parent):
        polynomials = [[1], [1], [0, 1]]
        for u, outgoing in pairs[v]:
            if u == parent:
                continue
            child = visit(u, v)
            for i in range(3):
                row = [0] * max(map(len, child))
                for j, costs in enumerate(child):
                    if (i, j) == ((0, 1) if outgoing else (1, 0)):
                        continue
                    for s, cost in enumerate(costs):
                        row[s] += cost
                polynomials[i] = multiply(polynomials[i], row, k)
        return polynomials
    return list(map(sum, zip_longest(*visit(0, None), fillvalue=0)))


def small_checks():
    for q in range(2, 41):
        c = [Fraction(1), Fraction(2), Fraction(3, 2)]
        pairs, tree = build(c, q)
        # Compare full polynomials for a few small instances.
        k = len(pairs) if q <= 6 else 6
        coeff, z = expanded(tree, k, q**3)
        assert coeff == condensed(pairs, k)
        if k == len(pairs):
            assert z == sum(a * q**(3 * (k - j)) for j, a in enumerate(coeff))
    print("Two-state vs three-state counts agree for Q = 2,...,40 (full through Q = 6).")


def example():
    c = [Fraction(i) for i in (1, 1, 8, 8, 64)]
    pairs, tree = build(c, 64)
    assert len(tree) == 680
    a, _ = expanded(tree, 4)
    assert a == condensed(pairs, 4)
    for j, floor in enumerate((381, 26, 327), start=1):
        ratio = Fraction(a[j - 1] * a[j + 1], a[j]**2)
        assert floor < ratio * 100 < floor + 1
    print("680-vertex example: all three stated intervals verified.")


def tv_checks():
    k = 3
    for eps in (Fraction(1, 8), Fraction(1, 16)):
        q = ceil((2 * (k + 1) / eps)**6)
        activity = q**3
        largest, worst = 0, 0
        for mask in range(1, 2**(k + 1)):
            target = [Fraction((mask >> i) & 1, mask.bit_count()) for i in range(k + 1)]
            p = [(1 - eps / 2) * value + eps / (2 * (k + 1)) for value in target]
            c = [value / p[0] for value in p]
            pairs, tree = build(c, q)
            largest = max(largest, len(tree))
            coeff, z = expanded(tree, k, activity)
            assert coeff == condensed(pairs, k)
            # All probability outside the target window is included in 1-overlap.
            numerators = [a * activity**(len(pairs) - i) for i, a in enumerate(coeff)]
            overlap = sum(min(z * a, b) for a, b in zip(target, numerators))
            assert 0 <= z - overlap <= eps * z
            worst = max(worst, ceil(10**6 * (z - overlap) / z))
        print(f"15 uniform subset laws on 0..{k}, eps = {eps}, Q = {q}: "
              f"TV <= {worst}/1000000, largest tree = {largest} vertices.")


def sign_checks():
    h = 2
    for r in range(1, 6):
        largest = 0
        for signs in product((False, True), repeat=r):
            c = [Fraction(1), Fraction(1)]
            for reverse in signs:
                ratio = Fraction(4 * h) if reverse else Fraction(1, 4 * h)
                c.append(ratio * c[-1]**2 / c[-2])
            # Smaller Q than the theorem's sufficient choice. Check directly.
            q = max(2**16, 16 * ceil(max(c) / min(c)))
            pairs, tree = build(c, q)
            largest = max(largest, len(tree))
            a, _ = expanded(tree, r + 1)
            assert a == condensed(pairs, r + 1)
            for j, reverse in enumerate(signs, start=1):
                neighbors = a[j - 1] * a[j + 1]
                square = a[j]**2
                assert neighbors > h * square if reverse else square > h * neighbors
        print(f"All {2**r} sign patterns on offsets 1..{r}, H = {h}, "
              f"largest tree = {largest} vertices.")


def graph_checks():
    """Graph variant. Sum over all legal path strings, including zeros.

    Compute the binary branches by a bottom-up recurrence independent of
    the graph inequalities. All polynomials use ordinary vacancy counts.
    """
    for r in range(1, 5):
        k = r + 1
        h = 8
        beta = h**(2 * r)
        q = beta**16
        a = q**2
        known = {1: ([1], [1]), 2: ([2, 1], [1, 1])}

        def add(*args):
            return [sum(t) for t in zip_longest(*args, fillvalue=0)]

        def mul(*args):
            result = [1]
            for arg in args:
                result = multiply(result, arg, k)
            return result

        def branch(m):
            jobs = []
            while m not in known:
                jobs.append(m)
                m = m - 1 if m % 2 == 0 else (m - 1) // 2
            total, forced = known[m]
            for size in reversed(jobs):
                if size % 2:
                    total = mul(total, known[2][0])
                    forced = mul(forced, known[2][1])
                forced = add(forced, mul([0, 1], total))
                total = add(total, forced)
                assert total[0] == size and forced[0] == 1
                known[size] = total, forced
            return total, forced

        f, g = branch(a)
        xp, xm, x0 = mul(f, f, g), mul(g, g, f), mul([0, 1], f, f, f)
        xsum = add(xp, xm, x0)
        for signs in product((False, True), repeat=r):
            b = [h**r]
            for reverse in signs:
                b.append(b[-1] * h if reverse else b[-1] // h)
            weights = []
            c = [1]
            for bi in b:
                c.append(c[-1] * bi)
                f, g = branch(q * bi)
                weights.append([mul(g, xsum), mul(f, add(xm, x0)),
                                mul([0, 1], f, xsum)])
            coeff = [0] * (k + 1)
            for states in product(range(3), repeat=k):
                if any(state == 0 and 1 in states[i + 1:]
                       for i, state in enumerate(states)):
                    continue
                row = mul(*(w[j] for w, j in zip(weights, states)))
                coeff = add(coeff, row)
            for j, value in enumerate(c):
                base = a**(2 * k) * q**(3 * j) * value
                assert base <= coeff[j] < 2 * base
        print(f"Bipartite graph bounds for all {2**r} patterns on 1..{r}, H = 2.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Verification requires Python assertions.")
    small_checks()
    example()
    tv_checks()
    sign_checks()
    graph_checks()
    print("All finite checks passed.")
