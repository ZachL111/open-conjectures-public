"""Exact tests for the discounted walk and the subcubic example."""
from fractions import Fraction as F
from itertools import combinations


def connected(n):
    edges = list(combinations(range(n), 2))
    for bits in range(1 << len(edges)):
        adj = [[] for _ in range(n)]
        for k, (i, j) in enumerate(edges):
            if bits >> k & 1:
                adj[i].append(j)
                adj[j].append(i)
        seen = {0}
        for _ in range(n):
            seen |= {j for i in seen for j in adj[i]}
        if len(seen) == n:
            yield adj


def solve(A, b):
    """Gauss-Jordan elimination on a system with nonzero pivots."""
    n = len(A)
    m = [list(map(F, row + [v])) for row, v in zip(A, b)]
    for i in range(n):
        m[i] = [v / m[i][i] for v in m[i]]
        for j in range(n):
            if j != i and m[j][i]:
                m[j] = [u - m[j][i] * v for u, v in zip(m[j], m[i])]
    return [row[-1] for row in m]


def apply(P, h):
    return [sum(v*z for v,z in zip(row,h)) for row in P]


def transition(adj):
    return [[F(j in row, len(row)) for j in range(len(adj))] for row in adj]


def killed_system(P, y, rho):
    states = range(len(P))
    return [[(i == j) - (0 if i == y else rho * P[i][j])
             for j in states] for i in states]


def hits(P, y, t):
    h = [int(i == y) for i in range(len(P))]
    for _ in range(t):
        h = apply(P, h)
        h[y] = 0
    return h


def check_discount(adj, y, t):
    I = range(len(adj))
    d = list(map(len, adj))
    rho = F(t, t + 1)
    P = transition(adj)
    w = solve(killed_system(P, y, rho), [int(i == y) for i in I])
    assert all(0 < z <= 1 for z in w)
    v = [d[i]*w[i]**2 for i in I]
    assert sum(v) <= sum(d[i]*w[i] for i in I) <= d[y]/(1-rho)
    Q = [[rho*P[i][j]*w[j]/w[i] for j in I] for i in I]
    Q[y][y] += 1 - rho*apply(P, w)[y]
    assert all(min(row) >= 0 and sum(row) == 1 for row in Q)
    assert all(v[i]*Q[i][j] == v[j]*Q[j][i] for i in I for j in I)
    assert all(z <= 1/w[i]+1 for i,z in enumerate(apply(Q, [1/a for a in w])))
    orig, new = hits(P, y, t), hits(Q, y, t)
    assert all(new[i]*w[i] == rho**t*orig[i] for i in I)


def check_spine(m):
    # Single-edge attachments modifying Norris, Peres and Zhai, Claim 2.2.
    b = 1 << m
    parent = [None] + list(range(b))
    for k in range(m):
        base = len(parent)
        parent.append(1 << k)
        for j in range(1, (1 << (2*m-k)) - 1):
            parent.append(base+(j-1)//2)
    n = len(parent)
    adj = [[] for _ in range(n)]
    for i in range(1, n):
        j = parent[i]
        adj[i].append(j)
        adj[j].append(i)
    assert max(map(len, adj)) == 3 and len(adj[0]) == 1
    mu, var, size = [0]*n, [0]*n, [1]*n
    for i in reversed(range(1, n)):
        children = [j for j in adj[i] if j != parent[i]]
        size[parent[i]] += size[i]
        mu[i] = 2*size[i]-1
        var[i] = sum(var[j]+(mu[i]+mu[j])**2 for j in children)
        var[i] -= len(adj[i])*(mu[i]-1)**2
        assert var[i] >= 0
    first, variance = sum(mu[1:b+1]), sum(var[1:b+1])
    assert size[0] == n
    # Independent moment equations from every starting vertex.
    if m <= 3:
        A = killed_system(transition(adj), 0, 1)
        u = solve(A, [0]+[1]*(n-1))
        v = solve(A, [0]+[2*z-1 for z in u[1:]])
        assert u[b] == first and v[b]-u[b]**2 == variance
    print("m", m, "order", n, "mean", first, "variance", variance)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    for n in range(2, 6):
        count = 0
        for G in connected(n):
            count += 1
            # All labels are generated, so target 0 suffices.
            for t in (1, 2, 5, 9):
                check_discount(G, 0, t)
        print("n", n, "connected labeled graphs", count, flush=True)
    for m in range(2, 7):
        check_spine(m)
    print("All exact tests passed. Direct moment equations checked for m=2,3.")
