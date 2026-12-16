"""Exact small checks of the maximum Euler-Sombor index with fixed diameter."""
from collections import Counter
from functools import lru_cache
from itertools import combinations
from math import isqrt


def chain(sizes):
    parts, start = [], 0
    for size in sizes:
        parts.append(range(start,start+size))
        start += size
    edges = []
    for i,part in enumerate(parts):
        edges.extend(combinations(part,2))
        if i:
            edges.extend((u,v) for u in parts[i-1] for v in part)
    return edges


def maximizers(n, d, lam):
    if d == 1:
        yield (n,)
        return
    if d <= 3:
        positions = (1,)
    elif d <= 5 or lam in (0, 1):
        positions = (2,)
    elif lam == 2:
        positions = range(2, d - 1)
    else:
        positions = range(3, d - 2)
    for i in positions:
        layers = [1] * (d + 1)
        layers[i] = n - d
        yield tuple(layers)


def graph(n,edges):
    g = [set() for _ in range(n)]
    for u,v in edges:
        g[u].add(v)
        g[v].add(u)
    diameter = -1
    layers = set()
    for start in range(n):
        frontier,seen,levels = {start}, {start}, [1]
        while True:
            frontier = set().union(*(g[v] for v in frontier)) - seen
            if not frontier:
                break
            levels.append(len(frontier))
            seen.update(frontier)
        if len(seen)<n:
            return None
        if len(levels)-1 > diameter:
            diameter = len(levels)-1
            layers.clear()
        if len(levels)-1 == diameter:
            layers.add(tuple(levels))
    return diameter, layers, [len(a) for a in g]


@lru_cache(None)
def split(rad):
    a = max(i for i in range(1,isqrt(rad)+1) if rad % (i*i)==0)
    return a, rad//(a*a)


def spectrum(edges, degrees, lam):
    a = Counter()
    for i,j in edges:
        x,y = degrees[i], degrees[j]
        if lam == "elliptic":
            c,r = split(x*x + y*y)
            a[r] += c * (x+y)
        else:
            c,r = split(x*x+y*y+lam*x*y)
            a[r] += c
    return a


def certified_less(a,b):
    scale = 10**16
    upper = sum(c*(isqrt(r*scale**2)+1) for r,c in a.items())
    lower = sum(c*isqrt(r*scale**2) for r,c in b.items())
    return upper < lower


@lru_cache(None)
def target(n,d,lam):
    shapes = set(maximizers(n, d, lam))
    best = None
    for shape in shapes:
        edges = chain(shape)
        actual, _, deg = graph(n, edges)
        assert actual == d
        result = spectrum(edges, deg, lam), len(edges)
        assert best is None or result == best
        best = result
    return best[0], best[1], shapes


def check(n,edges):
    result = graph(n,edges)
    if not result:
        return False
    d, layers, deg = result
    for lam in (0, 1, 2, "elliptic"):
        top,m,shapes = target(n,d,lam)
        score = spectrum(edges,deg,lam)
        # A matching sequence of distance layers with all feasible edges
        # identifies the predicted graph up to isomorphism.
        expected = d==1 or (len(edges)==m and not shapes.isdisjoint(layers))
        if expected:
            assert score == top
        else:
            assert certified_less(score,top), (n,d,edges,score,top)
    return True


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions")
    count = 0
    for n in range(2,7):
        pairs = list(combinations(range(n),2))
        for mask in range(1<<len(pairs)):
            count += check(n,[e for j,e in enumerate(pairs) if (mask>>j)&1])
    print(count,"connected labeled graphs, n = 2..6")
    count = 0
    for n in range(3,15):
        for mask in range(1<<(n-2)):
            cuts = [0,1]+[j+2 for j in range(n-2) if (mask>>j)&1]+[n]
            parts = [b-a for a,b in zip(cuts,cuts[1:])]
            count += check(n,chain(parts))
    print(count,"clique chains with first layer singleton, n = 3..14")
    print("All maximizers and strict comparisons passed for lambda = 0, 1, 2 and elliptic")
