"""Finite checks for the two-step reversible-chain estimates."""
from fractions import Fraction as F
from itertools import combinations,permutations
from math import exp,log,sqrt


def graphs(n):
    # Representative generation adapted from ../consensus/check.py.
    pairs = list(combinations(range(n),2))
    seen = set()
    for mask in range(1<<len(pairs)):
        if mask in seen:
            continue
        g = [set() for _ in range(n)]
        for k,(u,v) in enumerate(pairs):
            if mask>>k&1:
                g[u].add(v)
                g[v].add(u)
        reached = {0}
        todo = [0]
        while todo:
            u = todo.pop()
            for v in g[u]-reached:
                reached.add(v)
                todo.append(v)
        if len(reached)<n:
            continue
        for p in permutations(range(n)):
            seen.add(sum(1<<k for k,(u,v) in enumerate(pairs) if p[v] in g[p[u]]))
        yield [[int(v in g[u]) for v in range(n)] for u in range(n)]


def rowmean(row,h):
    return sum(p*h[j] for j,p in row.items())


def step(P,h):
    return [rowmean(row,h) for row in P]


def entropy(mu,h):
    return sum(p*v*log(v) for p,v in zip(mu,h) if v)


def test(c,A,x,times):
    n = len(c)
    d = list(map(sum,c))
    Q = [{v:F(w,d[u]) for v,w in enumerate(row) if w} for u,row in enumerate(c)]
    # First visit computed by killing on entry, starting as a point mass.
    mass = [F(i==x) for i in range(n)]
    hits = [F(0)]
    for _ in range(max(times)+1):
        new = [F(0)]*n
        for i,row in enumerate(Q):
            for j,p in row.items():
                new[j] += mass[i]*p
        hits.append(sum(new[j] for j in A))
        for j in A:
            new[j] = F(0)
        mass = new
    # Signed copies.
    states = [(i,s) for i in range(n) for s in ([0] if i in A else [1,-1])]
    mu = [F(d[i],sum(d)*(2 if s else 1)) for i,s in states]
    P = []
    for i,s in states:
        row = {}
        for k,(j,z) in enumerate(states):
            if j in Q[i] and s*z>=0:
                row[k] = Q[i][j]/(2 if not s and z else 1)
        assert sum(row.values())==1
        P.append(row)
    assert all(mu[i]*p==mu[j]*P[j][i] for i,row in enumerate(P)
               for j,p in row.items())
    r = states.index((x,1))
    H = log(1/mu[r])
    B = 1/min(min(row.values()) for row in P)
    f = [[F(i==r)/w for i,w in enumerate(mu)]]
    h = [[F(s) for _,s in states]]
    for _ in range(max(times)+1):
        f.append(step(P,f[-1]))
        h.append(step(P,h[-1]))
    for t in times:
        p = hits[t]+hits[t+1]
        assert p==h[t-1][r]-h[t+1][r]
        tot_var = F(0)
        tot_ent = 0.
        for s in range(t):
            cov = F(0)
            for i,row in enumerate(P):
                m = f[s+1][i]
                for j,v in row.items():
                    u = h[t-1-s][j]-h[t-s][i]
                    assert abs(u)<=1
                    cov += mu[i]*v*f[s][j]*u
                    tot_var += mu[i]*m*v*u*u
                    if f[s][j]:
                        tot_ent += mu[i]*v*f[s][j]*log(f[s][j]/m)
            assert cov==p
        assert tot_var==sum(w*(f[t+1][j]*h[0][j]**2-f[1][j]*h[t][j]**2)
                            for j,w in enumerate(mu))
        assert 0<=tot_var<=1
        assert abs(tot_ent-(H-entropy(mu,f[t])))<1e-10
        if B>1:
            assert t*p <= 2*sqrt(B*H/log(B))+1e-10
        for z in (.25,.5,1,2,3):
            assert z*t*p <= H+exp(z)-1-z+1e-10


def path(l,B):
    c = [[0]*(l+1) for _ in range(l+1)]
    for j in range(l):
        c[j][j+1] = c[j+1][j] = (B-1)**j
    return c


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for n in range(2,6):
        cases = 0
        for c in graphs(n):
            for mask in range(1,(1<<n)-1):
                A = {j for j in range(n) if mask>>j&1}
                for x in set(range(n))-A:
                    test(c,A,x,[1,2,5])
                    cases += 1
        print("n",n,"connected graph, target and start cases",cases,flush=True)
    test([[5,1,0],[1,3,7],[0,7,13]],{0},2,[1,2,3,11,16])
    for B in [3,10,100,1000]:
        for l in [2,4,10]:
            test(path(l,B),{l},0,[l-1,l,l+1,l+2])
    print("Passed weighted example with loops and 12 biased paths.")
    print("Covariances, variance and signed survival exact. Logarithmic tests numerical.")
