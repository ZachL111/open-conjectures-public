"""Exact fixation probabilities using absorption equations, without the urn argument."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb


def solve(states,transition,boundary):
    # Fraction-free elimination followed by a residual check.
    ids = {s:i for i,s in enumerate(states)}
    rows = [transition(s) for s in states]
    n = len(rows)
    a = [[0]*(n+1) for _ in rows]
    for i,row in enumerate(rows):
        for s,w in row.items():
            a[i][i] += w
            if s in ids:
                a[i][ids[s]] -= w
            else:
                a[i][n] += w*boundary(s)
    den = 1
    for i in range(n-1):
        piv = a[i][i]
        assert piv>0
        for j in range(i+1,n):
            z = a[j][i]
            for h in range(i+1,n+1):
                q,r = divmod(piv*a[j][h]-z*a[i][h],den)
                assert r==0
                a[j][h] = q
        den = piv
    x = {}
    for i in reversed(range(n)):
        x[states[i]] = (F(a[i][n])-sum(x[states[j]]*a[i][j]
                                     for j in range(i+1,n)))/a[i][i]
    for s,row in zip(states,rows):
        assert sum(w*(x[s]-(x[t] if t in x else boundary(t))) for t,w in row.items())==0
    return x


def cycle(n,rates):
    def canonical(s):
        return min(t[k:]+t[:k] for t in [s,s[::-1]] for k in range(n))
    def transition(s):
        row = Counter()
        for i,z in enumerate(s):
            for j in [(i-1)%n,(i+1)%n]:
                t = list(s)
                t[i] = s[j]
                row[canonical(tuple(t))] += rates[z]
        return row
    states = [s for s in product(range(len(rates)),repeat=n) if
              s==canonical(s) and len(set(s))>1]
    return solve(states,transition,lambda t:int(t[0]!=0)),canonical


def compositions(n,h):
    if h==1:
        yield (n,)
    else:
        for k in range(n+1):
            for t in compositions(n-k,h-1):
                yield (k,)+t


def complete(n,rates):
    def transition(s):
        row = Counter()
        for i,u in enumerate(s):
            for j,v in enumerate(s):
                if i!=j and u*v:
                    t = list(s)
                    t[i] -= 1
                    t[j] += 1
                    row[tuple(t)] += u*v*rates[i]
        return row
    states = [s for s in compositions(n,len(rates)) if max(s)<n]
    return solve(states,transition,lambda t:int(t[0]==0))


def above(v,r,n,i,j):
    # v > H(N i/m) of the conjecture, decided by integer powers
    return (v*(r**n-1)+1)**(i+j) > r**(n*j)


def check(n,rates):
    r = rates[1]
    scores = complete(n,rates)
    def H(t):
        return F(r**(n-t)-1,r**n-1)
    count, worst = 0, F(0)
    for s,x in scores.items():
        i,j = s[:2]
        m = i+j
        if i*j==0:
            continue
        if m==n:
            assert x==H(i)
            continue
        count += 1
        lo = sum(H(u)*comb(u-1,i-1)*comb(n-u-1,j-1)
                 for u in range(i,n-j+1))/comb(n-1,m-1)
        assert above(lo,r,n,i,j)
        assert lo < x < H(i)
        bound = r*(n-1)*sum(F(1,k) for k in range(1,n-m+1))/rates[2]
        assert x-lo <= bound
        worst = max(worst,(x-lo)/bound)
    return count,worst


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    rates = (1,4,5)
    xs,key = cycle(3,rates)
    tri = xs[key((0,1,2))]
    assert tri==F(47,217)==complete(3,rates)[1,1,1] and tri>F(1,9)
    print("triangle",tri,"proposed upper",F(1,9))
    rates = (1,4,1024)
    xs,key = cycle(5,rates)
    c = xs[key((0,1,1,0,2))]
    b = complete(5,rates)[2,2,1]
    assert F(15,1023)<=c<F(31,1023)<b
    assert not above(c,4,5,2,2) and above(b,4,5,2,2)   # negative control: the cycle value stays below the conjectured level
    print("cycle",c,"proposed upper",F(31,1023),"complete",b)
    for rates in [(1,2,3),(1,4,5),(1,4,1024),(1,2,3,7)]:
        res = [check(n,rates) for n in range(3,9)]
        print("rates",rates,"states tested with i,j,k>0",sum(c for c,w in res),
              "largest (error - L)/bound",max(w for c,w in res))

