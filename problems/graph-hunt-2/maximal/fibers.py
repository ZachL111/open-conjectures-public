"""Spot checks of the constrained Erdős–Sachs switch in Section 4."""
from collections import Counter
from fractions import Fraction as F
from math import factorial


def construct(parents, d, g):
    h = 2 + d * sum((d-1)**r for r in range(g))
    w = 2*h
    n = 1 + len(parents)
    tree = [set() for _ in range(n)]
    colors = [0]
    adj = [set() for _ in range(n*w)]

    def link(x, y):
        assert x != y and y not in adj[x]
        adj[x].add(y)
        adj[y].add(x)

    for i, j in enumerate(parents, 1):
        assert 0 <= j < i
        tree[i].add(j)
        tree[j].add(i)
        colors.append(1-colors[j])
        for t in range(w):
            link(i*w+t, j*w+t)

    def red(x):
        return (x % w < h) == (colors[x // w] == 0)

    def ball(x, radius):
        layer = {x}
        seen = {x}
        for _ in range(radius):
            layer = {z for y in layer for z in adj[y]} - seen
            seen.update(layer)
        return seen

    count = 0
    for i in range(n):
        part = range(i*w, (i+1)*w)
        for u in part:
            if not red(u):
                continue
            while len(adj[u]) < d:
                near = ball(u, g-2)
                free = [v for v in part if not red(v) and len(adj[v]) < d]
                if any(v not in near for v in free):
                    link(u, next(v for v in free if v not in near))
                    continue
                v = free[0]
                far = set(part) - ball(u, g) - ball(v, g)
                z = min(far)
                if len(adj[z]) < d:
                    link(z, v if red(z) else u)
                    continue
                t = min(a for a in adj[z] if a // w == i)
                x, y = (z, t) if red(z) else (t, z)
                adj[x].remove(y)
                adj[y].remove(x)
                link(u, y)
                link(x, v)
                count += 1

    # Verify every neighborhood from scratch. For each edge, delete it
    # temporarily and ensure no shorter-than-g cycle used this edge.
    for a, nb in enumerate(adj):
        assert len(nb) == d
        j = a // w
        expected = Counter(tree[j])
        expected[j] = d-len(tree[j])
        assert Counter(z // w for z in nb) == +expected
        for b in sorted(nb):
            assert red(a) != red(b) and a in adj[b]
            if a < b:
                adj[a].remove(b)
                adj[b].remove(a)
                assert b not in ball(a, g-2)
                link(a, b)
    print(f"d={d} g={g} vertices={n*w} switches={count}")
    return count


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    switches = sum(construct([0, 0, 1, 1, 3], d, g)
                   for d, g in [(3, 4), (3, 6), (4, 4), (4, 5)])
    assert switches > 0
    p = F(1457492055, 2**32) - F(310*(16*256+32), 2**40)
    assert p > F("0.339345")
    log_upper = sum(F(2, (2*j+1)*3**(2*j+1)) for j in range(6)) + F(2*9, 8*13*3**13)
    assert log_upper < F("0.6932")
    assert sum(F(1, factorial(j)) for j in range(7)) > F("2.718")
    assert F(333, 106) > F("3.1415")
    assert (F("0.67869")*F("0.99")/F("0.6932"))**2 * 2*F("3.1415")*F("2.718") > 16
    print("Fiber counts, girth lower bounds and final comparison passed.")
