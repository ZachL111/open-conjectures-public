"""Finite checks for discrete copying updates and continuous-time ancestral walks.

Python 3.9+, standard library only. The layer examples deliberately set m=3
for small depths to exercise the construction before its asymptotic regime.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations
from math import ceil, lcm, log


def connect(g,x,y):
    assert x!=y and y not in g[x]
    g[x].add(y)
    g[y].add(x)


def connected(g):
    reached = {0}
    todo = [0]
    while todo:
        u = todo.pop()
        for v in g[u]-reached:
            reached.add(v)
            todo.append(v)
    return len(reached)==len(g)


def representatives(n):
    pairs = list(combinations(range(n),2))
    seen = set()
    for mask in range(1<<len(pairs)):
        if mask in seen:
            continue
        g = [set() for _ in range(n)]
        for k,(u,v) in enumerate(pairs):
            if mask>>k & 1:
                connect(g,u,v)
        if not connected(g):
            continue
        for p in permutations(range(n)):
            seen.add(sum(1<<k for k,(u,v) in enumerate(pairs) if p[v] in g[p[u]]))
        yield g


def transition(g,scale,bd,forward,state):
    out = Counter()
    if forward:
        # Vertex labels are normalized to a set partition after each update.
        for u,row in enumerate(g):
            for v in row:
                a,b = (u,v) if bd else (v,u)
                labels = list(state)
                labels[b] = labels[a]
                norm = {}
                t = tuple(norm.setdefault(x,len(norm)) for x in labels)
                if len(norm)>1 and t!=state:
                    out[t] += scale//len(row)
                elif len(norm)==1:
                    out[None] += scale//len(row)
    else:
        # Independently generate the occupied set of ancestral positions.
        for x in state:
            for y in g[x]:
                t = (state-{x})|{y}
                rate = scale//(len(g[y]) if bd else len(g[x]))
                out[t if len(t)>1 else None] += rate
    return out


def obtain(g,bd,forward):
    # In the forward system one update has total scaled weight n*scale.
    # Backward jumps have rates Q, so their holding times use just scale.
    n = len(g)
    scale = lcm(*map(len,g))
    s = tuple(range(n)) if forward else frozenset(range(n))
    states = [s]
    ids = {s:0}
    rows = []
    for s in states:
        row = transition(g,scale,bd,forward,s)
        for t in row:
            if t is not None and t not in ids:
                ids[t] = len(states)
                states.append(t)
        rows.append(row)
    k = len(states)
    a = [[0]*k+[scale*(n if forward else 1)] for _ in rows]
    for i,row in enumerate(rows):
        a[i][i] = sum(row.values())
        for t,r in row.items():
            if t is not None:
                a[i][ids[t]] -= r
    # Fraction-free elimination, then rational back substitution.
    den = 1
    for i in range(k-1):
        piv = a[i][i]
        assert piv>0
        for j in range(i+1,k):
            z = a[j][i]
            for h in range(i+1,k+1):
                q,r = divmod(piv*a[j][h]-z*a[i][h],den)
                assert r==0
                a[j][h] = q
        den = piv
    x = [0]*k
    for i in reversed(range(k)):
        x[i] = (F(a[i][k])-sum(x[j]*a[i][j] for j in range(i+1,k)))/a[i][i]
    for i,row in enumerate(rows):
        assert sum(w*(x[i]-(0 if t is None else x[ids[t]]))
                   for t,w in row.items())==scale*(n if forward else 1)
    return x[0]


def shifts(i,J,m):
    # Exact ceiling of 2^i*m^(i/J).
    target = (m**i) << (i*J)
    low,high = 0,m<<i
    while low+1<high:
        middle = (low+high)//2
        if middle**J>=target:
            high = middle
        else:
            low = middle
    assert (high-1)**J<target<=high**J
    return high


def layers(J,m,pad):
    assert m>=3
    R = ceil(m*J/log(m))
    n = R+m*((1<<(J+1))-1)+pad
    g = [set() for _ in range(n)]
    V = []
    pos = R
    for i in range(J+1):
        V.append(range(pos,pos+(m<<i)))
        pos += m<<i
    for j in range(2,R+1):
        connect(g,j-1,j//2-1)
    for t in range(m):
        connect(g,V[0][t],V[0][(t+1)%m])
    connect(g,0,V[0][0])
    for i in range(J):
        s = shifts(i,J,m)
        for j,y in enumerate(V[i+1]):
            for h in range(s):
                connect(g,y,V[i][(j+h)%len(V[i])])
        a,b = set(V[i]),set(V[i+1])
        assert all(len(g[u]&b)==2*s for u in a)
        assert all(len(g[v]&a)==s for v in b)
    for u in range(pos,n):
        for v in V[-1]:
            connect(g,u,v)
    assert connected(g)
    mass = sum((F(1,len(row)) for row in g),F(0))
    return n,sum(map(len,g))//2,round(float(mass),6)


def capped(n,D,bd):
    b = max(1,D//8)
    g = [set() for _ in range(n)]
    if bd:
        k = n//b
        for i in range(k):
            if i:
                connect(g,i*b,(i-1)*b)
            for j in range(1,b):
                connect(g,i*b,i*b+j)
        v = (k-1)*b
        for w in range(k*b,n):
            connect(g,v,w)
            v = w
    else:
        k = n//(4*b)
        for i in range(2*k):
            for u,v in combinations(range(i*b,(i+1)*b),2):
                connect(g,u,v)
            if i%k:
                connect(g,i*b,(i-1)*b)
        v = (k-1)*b
        for w in range(2*k*b,n):
            connect(g,v,w)
            v = w
        connect(g,v,k*b)
    assert connected(g) and max(map(len,g))<=D


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for n in range(2,6):
        times = []
        for g in representatives(n):
            t = [obtain(g,bd,True) for bd in [True,False]]
            assert all(t[i]==n*obtain(g,bd,False) for i,bd in enumerate([True,False]))
            times.append(t)
        print("n, connected classes, bd range, db range:",n,len(times),
              *[(str(min(xs)),str(max(xs))) for xs in zip(*times)])
    print("depth m extra vertices edges inverse_degree_mass")
    for J in range(3,7):
        for p in (0,1,17):
            print(J,3,p,*layers(J,3,p))
    checked = 0
    for n in range(8,101):
        for D in range(2,n):
            for bd in [True,False]:
                capped(n,D,bd)
                checked += 1
    print("connected degree-capped examples through order 100:",checked)
