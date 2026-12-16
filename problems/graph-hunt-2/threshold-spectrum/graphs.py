"""Shared graph generators. No external packages are required."""
from itertools import combinations, product
from functools import lru_cache


def graph(n, edges):
    g = [set() for _ in range(n)]
    for u, v in edges:
        g[u].add(v)
        g[v].add(u)
    return g


def distances(g, i):
    d = [-1]*len(g)
    d[i] = 0
    q = [i]
    for u in q:
        for v in g[u]:
            if d[v] < 0:
                q.append(v)
                d[v] = d[u]+1
    return d


def connected(n):
    pairs = list(combinations(range(n), 2))
    for mask in range(1 << len(pairs)):
        edges = [e for i, e in enumerate(pairs) if mask & (1 << i)]
        if len(edges) < n-1:
            continue
        g = graph(n, edges)
        if -1 not in distances(g, 0):
            yield g, edges


def transmission(g):
    return tuple(sorted(sum(distances(g, x)) for x in range(len(g))))


def threshold(n, only_connected=False):
    for bits in product((0, 1), repeat=n-1):
        if only_connected and n>1 and not bits[-1]:
            continue
        yield graph(n, ((i, j) for j, b in enumerate(bits, 1) if b for i in range(j)))


# The multiset decomposition is adapted from ../triplet-sombor/check.py.
@lru_cache(None)
def rooted(n):
    if n == 1:
        return ((),)
    earlier = [(j, t) for j in range(1, n) for t in rooted(j)]
    def rec(m, start):
        if m == 0:
            yield ()
            return
        for i in range(start, len(earlier)):
            k, t = earlier[i]
            if k > m:
                break
            for forest in rec(m-k, i):
                yield (t,)+forest
    return tuple(rec(n-1, 0))


def tree(t):
    g = []
    def visit(u):
        x = len(g)
        g.append(set())
        for branch in u:
            y = visit(branch)
            g[x].add(y)
            g[y].add(x)
        return x
    visit(t)
    return g


def degree(g):
    return tuple(sorted(map(len, g), reverse=True))


def square(x, y):
    return sum((a-b)**2 for a,b in zip(x, y))
