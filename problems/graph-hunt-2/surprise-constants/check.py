"""Finite consistency tests for Leading constants for first visits.

Python 3.9+. Probability calculations use exact fractions. Logarithms
enter only in the sample choices and numerical comparisons of entropies.
"""
from fractions import Fraction as F
from itertools import combinations
from math import log, sqrt, prod
from collections import deque


def graphs(n):
    e = list(combinations(range(n), 2))
    for mask in range(1 << len(e)):
        g = [set() for _ in range(n)]
        for i,(x,y) in enumerate(e):
            if mask >> i & 1:
                g[x].add(y)
                g[y].add(x)
        reach = {0}
        for _ in g:
            reach |= set().union(*(g[i] for i in reach))
        if len(reach) == n:
            yield g


def backward(g,A,t):
    # s[h][x] = probability of survival past horizon h from x.
    n = len(g)
    s = [[F(x not in A) for x in range(n)]]
    for _ in range(t):
        s.append([sum(s[-1][y] for y in g[x])/len(g[x]) if x not in A
                  else F(0) for x in range(n)])
    hit = [[F(x in A) for x in range(n)]]
    for h in range(1, t+1):
        hit.append([s[h-1][x]-s[h][x] for x in range(n)])
    return s,hit


def bridges(g,A,x,tmax):
    n = len(g)
    vol = sum(len(g[y]) for y in A)
    s,hit = backward(g,A,tmax)
    a = [[F(y == x) for y in range(n)]]
    for _ in range(tmax):
        last = a[-1]
        a.append([F(0) if z in A else sum(last[v]/len(g[v]) for v in g[z])
                  for z in range(n)])
    total = paths = 0
    for t in range(2,tmax+1):
        p = hit[t][x]
        assert p == sum(a[t-1])-sum(a[t])
        assert p <= F(len(A),len(A)+1)
        if not p:
            continue
        total += 1
        alpha = p/2
        # Check the path likelihood directly, including each initial mass.
        def walk(path,wt):
            if len(path) == t+1:
                if path[-1] not in A:
                    return 0
                rev = F(len(g[path[-1]]),vol)
                rev /= prod(len(g[u]) for u in path[1:])
                assert wt/p == rev*vol/(p*len(g[x]))
                return 1
            v = path[-1]
            if v in A:
                return 0
            return sum(walk(path+[u],wt/len(g[v])) for u in g[v])
        paths += walk([x],F(1))


        q = alt = energy = F(0)
        for i in range(1,t):
            mass = F(0)
            for z in range(n):
                # Conditional distribution of position i.
                prob = a[i][z]*hit[t-i][z]/p
                for v in g[z]:
                    d = s[t-i-1][v]-s[t-i][z]
                    energy += a[i][z]*d**2/len(g[z])
                    # Ordered transition v -> z, conditioned on success.
                    value = a[i-1][v]*hit[t-i][z]/(len(g[v])*p)
                    mass += value
                    if d >= alpha/2:
                        q += value
                        alt += prob/len(g[z])
                    assert (s[t-i-1][v]-s[t-i+1][v]
                            == hit[t-i][v]+hit[t-i+1][v])
            assert mass == 1
        assert energy <= 1
        q /= t-1
        alt /= t-1
        gamma = 4/((t-1)*p*alpha**2)
        assert q >= 1-alpha/p-gamma and alt <= gamma
        def term(a,b):
            return float(a)*log(float(a/b)) if a else 0.0
        divergence = term(q,alt)+term(1-q,1-alt)
        assert log(float(vol/(len(g[x])*p)))+1e-12 >= (t-1)*divergence
    return total,paths


def construction(n,D,K):
    # Materialize the graph, then compute distances and the exact first
    # atom from each possible starting level by a separate BFS recursion.
    b = int(sqrt(min(log(D*K),D/32)))
    assert b >= 2 and max(D,K) < n
    B = b*b
    U,V = max(K,D),min(K,D)
    r = 0
    while 8*b**(r+1) <= V:
        r += 1
    if r == 1:
        r = 0
    l = 0
    while 8*b**r*B**(l+1) <= U:
        l += 1
    g = []
    def add(k):
        i = len(g)
        g.extend(set() for _ in range(k))
        return list(range(i,i+k))
    def join(a,c):
        for u in a:
            for v in c:
                assert u != v and v not in g[u]
                g[u].add(v)
                g[v].add(u)
    roots = add(1)
    for _ in range(l):
        z = []
        for x in roots:
            row = add(B)
            join([x],row)
            z.extend(row)
        roots = z
    if r == 0:
        A = add(K)
        join(roots,A)
        final = F(K,K+1)
    else:
        terminal = []
        for x in roots:
            before = [x]
            for i in range(2,r+1):
                z = add(b**i)
                join(before,z)
                before = z
            terminal.extend(before)
        if K >= D:
            A = terminal
            final = F(1)
        else:
            A = add(b**r)
            join(terminal,A)
            final = F(b,b+1)


    old = len(g)
    tail = A[0]
    while len(g)<n:
        z = add(1)
        join([tail],z)
        tail = z[0]
    assert len(g)==n and len(A)<=K and max(map(len,g))<=D
    queue = deque(A)
    dist = {x:0 for x in A}
    prob = {x:F(1) for x in A}
    while queue:
        x = queue.popleft()
        for y in g[x]:
            if y not in dist:
                queue.append(y)
                dist[y] = dist[x]+1
                prob[y] = F(0)
            if dist[y] == dist[x]+1:
                prob[y] += prob[x]/len(g[y])
    assert len(dist)==n
    assert dist[0] == (l+1 if not r else l+r-(K>=D))
    for x in range(old):
        t = dist[x]
        assert t <= dist[0]
        if t:
            assert prob[x] >= F(B,B+1)**t * final
    return (r == 0, K>=D),dist[0],prob[0]


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for n in range(2,5):
        cases = paths = 0
        for g in graphs(n):
            for mask in range(1,(1<<n)-1):
                A = {i for i in range(n) if mask >> i & 1}
                for x in set(range(n))-A:
                    a,b = bridges(g,A,x,6)
                    cases += a
                    paths += b
        print("order",n,"positive bridge cases",cases,"successful paths",paths)
    types = set()
    for n,D,K in [(161,160,1),(513,512,4),(513,512,20),(513,512,32),
                  (550,345,512),(1211,1210,911),(4097,256,4096),
                  (9001,9000,70),(9001,9000,54),(9001,9000,9000)]:
        kind,depth,p = construction(n,D,K)
        types.add(kind)
        print("n D K",n,D,K,"distance",depth,"first atom",str(p))
    assert len(types)==3
