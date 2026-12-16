"""Search merge orders. Identities from arXiv:math/0511635 (2.1), (2.2),
arXiv:1701.07016 (3.4). A negative order disproves termwise polynomiality."""
from itertools import product
from functools import lru_cache


def forests(nodes,s):
    if s==1:
        for z in trees(nodes):yield (z,)
        return
    for subset in range(1,2**len(nodes)-1,2):
        left=tuple(a for i,a in enumerate(nodes) if subset>>i&1)
        right=tuple(a for i,a in enumerate(nodes) if not subset>>i&1)
        if len(right)<s-1:continue
        for L in trees(left):
            for R in forests(right,s-1):
                yield (L,)+R


def trees(nodes):
    if len(nodes)==1:
        yield nodes[0]
        return
    for k in (2,3):
        yield from forests(nodes,k)


@lru_cache(None)
def evaluate(tree,t,d):
    if isinstance(tree,int):return ((t[tree//2]+tree%2,0),)
    out={}
    for values in product(*(evaluate(r,t,d) for r in tree)):
        nodes,weights=zip(*values)
        mult=sum(weights)+sum((a+b)//d for i,a in enumerate(nodes) for b in nodes[:i])
        for v in range(min(nodes)+1):
            q=mult+sum((a-v)//d for a in nodes)
            if len(nodes)==3:q-=(sum(nodes)-v)//d
            out[v]=max(q,out.get(v,q))
    return tuple(sorted(out.items()))


def good(tree,m):
    for t in product(range(1,4),repeat=m):
        A=[t[0],t[-1]+1,t[0]+t[-1]+1]+[a+b+s for a,b in zip(t,t[1:]) for s in range(2)]
        for d in range(2,3*max(t)+4):
            if evaluate(tree,t,d)[0][1]>sum(i//d for i in A):return False
    return True


def ternary(tree):
    return 0 if isinstance(tree,int) else int(len(tree)==3)+sum(map(ternary,tree))


if __name__=='__main__':
    for m in (2,3):
        histogram={}
        for tree in trees(tuple(range(2*m))):
            row=histogram.setdefault(ternary(tree),[0,0])
            row[0]+=1
            if good(tree,m):
                row[1]+=1
                if row[1]<=3:print(m,tree,flush=True)
        print(m,histogram)
