"""Direct checks using connected vertex triples, with exact integer intervals."""
from collections import Counter
from functools import lru_cache
from itertools import combinations
from math import isqrt


@lru_cache(None)
def rooted(n):
    # Rooted and cyclic enumeration adapted from ../euler-ranks/check.py.
    if n==1:
        return ((),)
    options=[(i,t) for i in range(1,n) for t in rooted(i)]
    def parts(left,begin):
        if not left:
            yield ()
            return
        for j in range(begin,len(options)):
            size,tree=options[j]
            if size>left:
                break
            for rest in parts(left-size,j):
                yield (tree,)+rest
    return tuple(parts(n-1,0))


def cycles(n):
    def sequences(left,prefix):
        if left==0:
            if len(prefix)>=3 and all(prefix<=s[i:]+s[:i]
                   for s in [prefix,prefix[::-1]] for i in range(len(prefix))):
                yield prefix
            return
        for k in range(1,left+1):
            for t in rooted(k):
                if not prefix or t>=prefix[0]:
                    yield from sequences(left-k,prefix+(t,))
    yield from sequences(n,())


def decode(parts):
    g=[]
    def grow(t):
        u=len(g)
        g.append(set())
        for child in t:
            v=grow(child)
            g[u].add(v)
            g[v].add(u)
        return u
    roots=[grow(t) for t in parts]
    if len(roots)>1:
        for i,u in enumerate(roots):
            v=roots[i-1]
            g[u].add(v)
            g[v].add(u)
    return g


@lru_cache(None)
def radical(r):
    b=max(k for k in range(1,isqrt(r)+1) if r%(k*k)==0)
    a=r//(b*b)
    return a,b,isqrt(a*10**28)


def sum_roots(counts):
    terms=Counter()
    lo=hi=0
    for r,m in counts.items():
        a,b,t=radical(r)
        terms[a]+=m*b
        lo+=m*b*t
        hi+=m*b*(t+1)
    return tuple(sorted((a,v) for a,v in terms.items() if v)),lo,hi


def index(g):
    deg=[len(row)**2 for row in g]
    counts=Counter()
    for i,j,k in combinations(range(len(g)),3):
        if (j in g[i])+(k in g[i])+(k in g[j])>=2:
            counts[deg[i]+deg[j]+deg[k]]+=1
    return sum_roots(counts)


def compare(x,y):
    if x[0]==y[0]:
        return 0
    if x[2]<y[1]:
        return -1
    if y[2]<x[1]:
        return 1
    raise ArithmeticError("Insufficient separation")


@lru_cache(None)
def spider(n,D):
    return sum_roots({D*D+2:(D-1)*(D-2)//2,D*D+5:D-1,D*D+8:1,9:1,12:n-D-3})


def tree_test(n):
    count=0
    seen=set()
    for t in rooted(n):
        g=decode((t,))
        degree=list(map(len,g))
        D=max(degree)
        if D==2:
            continue
        count+=1
        score=index(g)
        v=degree.index(D)
        shape=degree.count(1)==D and sum(degree[x]==1 for x in g[v])==D-1
        assert compare(score,spider(n,3))==int(not (shape and D==3))
        if D<=n-3:
            assert compare(score,spider(n,D))==int(not shape)
            if shape:
                seen.add(D)
    assert seen==set(range(3,n-2))
    return count


def unicyclic_test(n):
    count=0
    target=sum_roots({17:4,9:1,12:n-6}) if n>=6 else sum_roots({17:3,14:1})
    middle=sum_roots({12:n})
    a=(n-1)**2
    upper=sum_roots({a+8:1,a+5:2*(n-3),a+2:(n-3)*(n-4)//2})
    types=set()
    for seq in cycles(n):
        count+=1
        g=decode(seq)
        degree=list(map(len,g))
        score=index(g)
        low=len(seq)==3 and max(degree)==3 and degree.count(3)==1
        second=len(seq)==n
        high=max(degree)==n-1
        assert compare(score,target)==int(not low)
        assert compare(score,middle)==(-1 if low else int(not second))
        assert compare(score,upper)==-int(not high)
        types.add((low,second,high))
    assert sum(any(x[i] for x in types) for i in range(3))==3
    return count


def triangle_free(n):
    # Add vertices one at a time, choosing arbitrary independent earlier neighbors.
    g=[]
    def extend():
        u=len(g)
        if u==n:
            yield g
            return
        for mask in range(1<<u):
            row={v for v in range(u) if (mask>>v)&1}
            if any(g[v]&row for v in row):
                continue
            g.append(row)
            for v in row:
                g[v].add(u)
            yield from extend()
            for v in row:
                g[v].remove(u)
            g.pop()
    yield from extend()


def triangle_test(n):
    a=n//2
    b=n-a
    counts=Counter()
    counts[a*a+2*b*b]+=b*a*(a-1)//2
    counts[b*b+2*a*a]+=a*b*(b-1)//2
    upper=sum_roots(counts)
    count=hits=0
    for g in triangle_free(n):
        count+=1
        side=set(g[0])
        other=set(range(n))-side
        match=abs(len(side)-len(other))<=1 and all(
              row==(side if i in other else other) for i,row in enumerate(g))
        assert compare(index(g),upper)==-int(not match)
        hits+=int(match)
    assert hits
    return count


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    print("n nonpath_rooted_trees unicyclic_graphs labeled_triangle_free_graphs")
    for n in range(4,15):
        print(n,tree_test(n) if n>=6 else "-",unicyclic_test(n) if n>=5 else "-",
              triangle_test(n) if n<=7 else "-",flush=True)
