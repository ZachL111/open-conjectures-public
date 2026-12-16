"""Exact self-test by enumeration of unlabeled rooted trees of orders 3..13."""
from collections import Counter
from functools import lru_cache
from math import isqrt


@lru_cache(None)
def rooted(n):
    if n==1:
        return ((),)
    options = [(size,tree) for size in range(1,n) for tree in rooted(size)]
    def children(m,start):
        if m==0:
            yield ()
        else:
            for i in range(start,len(options)):
                size,tree = options[i]
                if size>m:
                    break
                for tail in children(m-size,i):
                    yield (tree,)+tail
    return tuple(children(n-1,0))


def decode(tree):
    adj=[]
    def visit(t,p=None):
        u=len(adj)
        adj.append([])
        if p is not None:
            adj[u].append(p)
            adj[p].append(u)
        for subtree in t:
            visit(subtree,u)
    visit(tree)
    return adj


@lru_cache(None)
def matching(tree):
    # First coordinate permits one incident child edge. Second forbids it.
    options=[matching(t) for t in tree]
    base=sum(x for x,y in options)
    return base+max([0]+[1+y-x for x,y in options]),base


def spectrum(counts):
    out=Counter()
    for (u,v),c in counts.items():
        rad=u*u+v*v
        factor=max(i for i in range(1,isqrt(rad)+1) if rad%(i*i)==0)
        out[rad//(factor*factor)]+=c*(u+v)*factor
    return +out


def predicted(n,beta):
    if beta==1:
        return spectrum({(n-1,1):n-1})
    q,h=divmod(n-1,beta)
    l=beta-h
    extra=min(beta-2,l*(q-1))
    lo=l+extra
    hi=2*beta-2-lo
    return spectrum({(q,1):l*q-lo,(q,2):lo,(q+1,1):h*(q+1)-hi,(q+1,2):hi})


def is_extremal(adj,beta):
    n=len(adj)
    if beta==1:
        return max(map(len,adj))==n-1
    color=[0]*n
    for u,row in enumerate(adj):
        for v in row:
            if v>u:
                color[v]=1-color[u]
    q,h=divmod(n-1,beta)
    for side in [0,1]:
        C=[v for v in range(n) if color[v]==side]
        if len(C)!=beta or any(len(adj[v])>2 for v in range(n) if color[v]!=side):
            continue
        if sorted(len(adj[v]) for v in C)!=[q]*(beta-h)+[q+1]*h:
            continue
        extra=sum(sum(len(adj[u])==2 for u in adj[v])-1 for v in C if len(adj[v])==q)
        if extra==min(beta-2,(beta-h)*(q-1)):
            return True
    return False


def check(n):
    seen=set()
    tested=0
    for tree in rooted(n):
        beta=matching(tree)[0]
        if 2*beta>=n:
            continue
        tested+=1
        g=decode(tree)
        actual=spectrum(Counter((len(g[i]),len(g[j])) for i in range(n) for j in g[i] if j>i))
        target=predicted(n,beta)
        if actual==target:
            assert is_extremal(g,beta), (g,beta)
            seen.add(beta)
        else:
            scale=10**14
            assert sum(c*isqrt(a*scale*scale) for a,c in actual.items()) > sum(
                c*(1+isqrt(a*scale*scale)) for a,c in target.items()),(g,beta)
            assert not is_extremal(g,beta)
    assert seen==set(range(1,(n-1)//2+1))
    return tested


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    print('n rooted tested')
    for n in range(3,14):
        print(n,len(rooted(n)),check(n))
