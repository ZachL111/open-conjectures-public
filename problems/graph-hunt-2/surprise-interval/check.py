"""Exact finite tests for the discrete two-copy argument."""
from fractions import Fraction as F
from itertools import product


def solve(A, b):
    # Adapted from ../surprise-target/check.py.
    n = len(A)
    M = [list(map(F,row+[r])) for row,r in zip(A,b)]
    for i in range(n):
        M[i] = [x/M[i][i] for x in M[i]]
        for j in range(n):
            if j != i:
                M[j] = [x-M[j][i]*y for x,y in zip(M[j], M[i])]
    return [z[-1] for z in M]


def dot(v, w):
    return sum(x*y for x,y in zip(v,w))


def forward(P, dist):
    return [dot(dist,col) for col in zip(*P)]


def masses(P, q):
    n = len(P)-1
    A = [[(i == j)-q*P[i][j] for j in range(n)] for i in range(n)]
    w = solve(A, [q*P[i][-1] for i in range(n)])+[F(1)]
    H = {u:[z*q**(-u)/(1+q) for z in w] for u in range(-32,1)}
    for u in range(1,10):
        H[u] = [dot(row,H[u-1]) for row in P[:-1]]+[1-q**(u+1)/(1+q)]
    d = {u:[z-y for z,y in zip(H[u],H[u-1])] for u in range(-31,10)}
    for u in range(-30,10):
        assert all(0 <= z <= 1 for z in H[u])
        for i in range(n):
            assert H[u][i] == dot(P[i],H[u-1])
            assert d[u][i] == dot(P[i],d[u-1])
            assert q*d[u][i] <= d[u-1][i] <= d[u][i]/q
    return d,H


def pair_test(P, L, i, d, H):
    n = len(P)-1
    q = F(L,L+1)
    delta = [F(j == i) for j in range(n+1)]
    G, dist = [], delta
    for r in range(2*L+1):
        G.append(dist[i]+(G[-1] if G else 0))
        dist = forward(P,dist)
    # Test the smoothed occupation identity with the time sum stopped at 12.
    dist = delta
    lhs, rhs = F(0), F(0)
    t = 7
    for s in range(12):
        lhs += dot(dist,d[t-s])
        dist = forward(P,dist)
        rhs += (s+1)*dist[-1]*d[t-s-1][-1]
        dist[-1] = F(0)
    rhs += 12*dot(dist,d[t-12])
    assert lhs == rhs
    # beta = 1/2. Compare adjacent dyadic ratios without real powers.
    if G[L]**2 <= L:
        return False
    h = 1
    while G[h]**6 <= 2*G[h//2]**6:
        h *= 2
        assert h <= 2*L
    prob = F(0)
    dist = delta
    for r in range(1,h+1):
        dist = forward(P,dist)
        if r > h//2:
            prob += dist[i]
            dist[i] = F(0)
    assert prob >= 1-G[h//2]/G[h]
    for u in (-1,0,5):
        # The law of one stopped process determines the independent pair.
        dist, stopped, cost = delta, [], F(0)
        for r in range(h):
            cost += sum(dist[j]**2*d[u-r][j] for j in range(n))
            dist = forward(P,dist)
            stopped.append((dist[-1],H[u-r-1][-1]))
            dist[-1] = F(0)
        law = stopped+list(zip(dist,H[u-h]))
        assert sum(p for p,z in law) == 1
        assert sum(p*z for p,z in law) == H[u][i]
        gain = sum(px*py*abs(x-y) for px,x in law for py,y in law)
        assert cost <= h*d[u][i]
        assert gain >= prob*q**h*h*d[u][i]/2
    return True


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    for n in (2,3):
        rows = [[F(x,2) for x in counts] for counts in product(range(3),repeat=n+1)
                if sum(counts)==2]
        total = high = 0
        for choices in product(rows,repeat=n):
            P = list(choices)+[[F(0)]*n+[F(1)]]
            for L in (2,3,5):
                d,H = masses(P,F(L,L+1))
                for i in range(n):
                    total += 1
                    high += pair_test(P,L,i,d,H)
        print("outside states",n,"cases",total,"high return",high,flush=True)
    print("Exact discrete checks passed.")
