"""Exact finite tests of the candidate bound and proof lemmas. Python 3.9+."""
from itertools import combinations
from random import Random


def component(n, edges, start=0, skip=None):
    vertices = {start}
    while True:
        old = len(vertices)
        for edge in edges:
            if edge == skip:
                continue
            i, j = edge
            if i in vertices or j in vertices:
                vertices.update(edge)
        if len(vertices) == old:
            return vertices


def distances(n, edges):
    # Compute all distances by Floyd-Warshall.
    d = [[n+1] * n for _ in range(n)]
    for i in range(n):
        d[i][i] = 0
    for i, j in edges:
        d[i][j] = d[j][i] = 1
    for k in range(n):
        for row in d:
            through = row[k]
            for j, val in enumerate(d[k]):
                if through + val < row[j]:
                    row[j] = through + val
    return d


def direct(d, edges, weights):
    # Use strict comparisons directly for the target quantity.
    mo = 0
    for u,v in edges:
        left = sum(w for row,w in zip(d, weights) if row[u] < row[v])
        right = sum(w for row,w in zip(d, weights) if row[v] < row[u])
        mo += abs(left-right)
    sigma = [sum(h*w for h,w in zip(row,weights)) for row in d]
    return len(edges)*sum(weights)-mo, sigma


def subgraph(vertices, root, edges, weights, extra):
    renumber = {v:i for i,v in enumerate(sorted(vertices))}
    subedges = [(renumber[i],renumber[j]) for i,j in edges if i in vertices and j in vertices]
    subweights = [weights[v] + (extra if v == root else 0) for v in sorted(vertices)]
    d = distances(len(vertices), subedges)
    return direct(d, subedges, subweights)


def test_graph(n, edges):
    d = distances(n, edges)
    if max(d[0]) > n:
        return 0,0,0
    bridges = []
    for u,v in edges:
        a = component(n, edges, u, (u,v))
        if v not in a:
            bridges.append((u,v,a,set(range(n))-a))
    if not bridges:
        # Compare against the exact cut estimate, independently of orientation.
        for x,y in combinations(range(n),2):
            f = [a-b for a,b in zip(d[x],d[y])]
            assert sum(abs(f[i]-f[j]) for i,j in edges) >= 4*d[x][y]
    for w in ([1]*n, [1+3*i for i in range(n)], [n+1]+[1]*(n-1)):
        deficit, sigma = direct(d, edges, w)
        gap = deficit - 2*min(sigma)
        assert gap >= 0, (edges,w,gap)
        assert (gap == 0) == (len(edges) == n-1), (edges,w,gap)
        for u,v,A,C in bridges:
            a, c = sum(w[x] for x in A), sum(w[x] for x in C)
            da, sa = subgraph(A,u,edges,w,c)
            dc, sc = subgraph(C,v,edges,w,a)
            assert deficit == da+dc+2*min(a,c)
            assert min(sigma) == min(sa)+min(sc)+min(a,c)
        # Reverse all ties on the second pass.
        for reverse in [False, True]:
            arrows = [(u,v) if sigma[u]>sigma[v] or (sigma[u]==sigma[v] and reverse)
                      else (v,u) for u,v in edges]
            twice_B = [sum(1+row[v]-row[u] for u,v in arrows) for row in d]
            assert sum(b*mass for b,mass in zip(twice_B,w)) == deficit
            if not bridges:
                assert all(twice_B[x]+twice_B[y] >= 4*d[x][y] for x,y in combinations(range(n),2))
                for y,b in enumerate(twice_B):
                    if b == min(twice_B):
                        assert all(t >= 2*h for t,h in zip(twice_B, d[y]))
    return 1, int(not bridges), len(bridges)


def run():
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    print("n connected bridgeless bridge_occurrences")
    for n in range(1,7):
        possible = list(combinations(range(n),2))
        out = [test_graph(n,[e for j,e in enumerate(possible) if mask & (1<<j)])
               for mask in range(1<<len(possible))]
        print(n, *(sum(column) for column in zip(*out)))
    rng = Random(20261215)
    for n in range(7,31):
        for density in [0,0.03,0.15,0.8]:
            edges = {(rng.randrange(v),v) for v in range(1,n)}
            edges.update(e for e in combinations(range(n),2) if rng.random() < density)
            assert test_graph(n,sorted(edges))[0] == 1
    print("96 seeded connected graphs of orders 7..30 passed")


if __name__ == "__main__":
    run()
