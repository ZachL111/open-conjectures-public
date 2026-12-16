"""Finite tests of the marked-tree reduction, using only Python's standard library."""
from collections import Counter
from functools import lru_cache
from itertools import product
from math import isqrt


# A radical sum is a canonical tuple of (squarefree radicand, integer coefficient).
def add(*items):
    coeff = Counter()
    for item in items:
        coeff.update(dict(item))
    return tuple(sorted((a,k) for a,k in coeff.items() if k))


def scale(x,k):
    return tuple((a,k*v) for a,v in x) if k else ()


def cmp(x,y):
    if x == y:
        return 0
    diff = add(x,scale(y,-1))
    unit = 10**14
    lo = sum((isqrt(a*unit**2)+(k<0))*k for a,k in diff)
    hi = sum((isqrt(a*unit**2)+(k>0))*k for a,k in diff)
    assert lo>0 or hi<0
    return 1 if lo>0 else -1


@lru_cache(None)
def f(x,y):
    a = x*x+y*y
    t = max(i for i in range(1,isqrt(a)+1) if a%(i*i)==0)
    return ((a//(t*t),(x+y)*t),)


@lru_cache(None)
def g(x):
    return add(f(x,2),scale(f(2,2),-1))


@lru_cache(None)
def h(x,y):
    return add(f(x,y),scale(g(x),-1),scale(f(2,y),-1))


def p(x):
    return add(scale(g(x),x),scale(g(1),x-2))


def q(x):
    return scale(h(x,1),-1)


@lru_cache(None)
def cost(x,D):
    return add(p(x),scale(q(D),2-x))


def thresholds():
    for x,y in [(q(18),p(3)),(p(3),q(19)),
                (q(40),add(p(4),scale(p(3),-1))),
                (add(p(4),scale(p(3),-1)),q(41)),
                (q(19),add(p(3),h(3,3))),
                (add(p(3),scale(h(3,3),2)),q(20)),
                (q(20),add(p(3),scale(h(3,3),3))),
                (add(p(3),scale(h(3,3),3)),q(21))]:
        assert cmp(x,y)<0
    print("All eight threshold comparisons passed")


def skeletons(r):
    # The first r symbols are marked vertices. Ignore repeated edge-type profiles.
    profiles = set()
    count = 0
    for b in range(r-1):
        n = r+b
        if n == 2:
            profiles.add((1,(),((0,0),)))
            count += 1
            continue
        for word in product(range(n),repeat=n-2):
            if any(word.count(i)<2 for i in range(r,n)):
                continue
            count += 1
            degrees = [1+word.count(i) for i in range(n)]
            labels = [0]*r+degrees[r:]
            work = degrees.copy()
            edges = []
            for v in word:
                u = work.index(1)
                edges.append((u,v))
                work[u] -= 1
                work[v] -= 1
            edges.append(tuple(i for i,d in enumerate(work) if d))
            pairs = tuple(sorted(tuple(sorted((labels[u],labels[v]))) for u,v in edges))
            profiles.add((max(degrees[:r]),tuple(sorted(degrees[r:])),pairs))
    return count,profiles


def update(table,key,value):
    if key not in table or cmp(value,table[key])<0:
        table[key]=value


def forest(r,D,a):
    # Each rooted tree in states[w] has weight w=sum(d-2). Its second resource
    # t=sum(d-1) excludes the one unit charged to the forest for each component.
    if a<=0:
        return scale(h(D,D),-a)
    R = r-2
    states = [{} for _ in range(R+1)]
    for w in range(1,R+1):
        for d in range(3,min(w+2,D-1)+1):
            # Attach children by ordered convolution, keeping a root-degree bound.
            level = {(d-2,d-1):cost(d,D)}
            for k in range(d+1):
                nxt = {}
                for (u,t),val in level.items():
                    if u==w:
                        update(states[w],(d,t,k),val)
                        continue
                    if k==d:
                        continue
                    for z in range(1,w-u+1):
                        for (j,v,c),pval in states[z].items():
                            if c<j and t+v<a:
                                update(nxt,(u+z,t+v),add(val,h(d,j),pval))
                level = nxt
    best = [{} for _ in range(R+1)]
    best[0][0] = ()
    result = ()
    for w in range(R+1):
        for t,val in best[w].items():
            if cmp(val,result)<0:
                result=val
            for z in range(1,R-w+1):
                for (d,v,k),price in states[z].items():
                    if t+v+1<=a:
                        update(best[w+z],t+v+1,add(val,price))
    return result


def simple(r,D,a):
    if a<=0 or D<=18:
        return 0,0
    last = min(r-2,(a-1)//2)
    b = min(last,a//3)
    if D==20 and a%3 and b<last:
        b+=1
    if D>=21:
        b=last
    return b,max(0,3*b-a)


def test(r,profiles,D,a):
    best = None
    structures = set()
    for cap,ds,edges in profiles:
        if cap>D or max(ds,default=0)>=D:
            continue
        u = r-1+a-sum(d-1 for d in ds)
        if u<0:
            continue
        base = add(*(cost(d,D) for d in ds))
        # Enumerate every choice of edges left unsubdivided. The first
        # subdivision strictly improves the score, so use as many as possible.
        t = max(0,len(edges)-u)
        from itertools import combinations
        for keep in set(combinations(edges,t)):
            val = add(base,*(h(x or D,y or D) for x,y in keep))
            if best is None or cmp(val,best)<0:
                best,structures=val,set()
            if val==best:
                structures.add((ds,keep))
    assert best==forest(r,D,a),(r,D,a,best,structures)
    for ds,keep in structures:
        if a>=0:
            assert all(x and y for x,y in keep)
        if D<=40 or a<=0:
            b,t = simple(r,D,a)
            assert ds==(3,)*b
            assert keep==((0,0),)*max(0,-a)+((3,3),)*t
    return len(structures)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions")
    thresholds()
    print("r labeled_skeletons edge_profiles cases optimal_profiles")
    for r in range(2,6):
        count,profiles = skeletons(r)
        cases = [test(r,profiles,D,a) for D in (4,5,10,18,19,20,21,40,41,42,80,1000)
                 for a in range(1-r,3*(r-2)+3)]
        print(r,count,len(profiles),len(cases),sum(cases))
