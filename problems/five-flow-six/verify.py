"""Finite checks for the oddness-six paper. Python 3.9+, standard library only."""
from itertools import product, combinations
from fractions import Fraction as Q
from collections import Counter, deque
from random import Random

def cuts():
    # k<9 follows from d>=2k-z and z<=3. Therefore d<=13.
    rows = set()
    for k, z, m, n, r in product(range(1,9), range(-3,4), range(14), range(14), range(14)):
        d = m+n+r
        if d<4 or 5*k<=3*d or (n+r)%2:
            continue
        if m<k or (m-k)%2 or n<abs(k-z) or (n-k+z)%2:
            continue
        assert m==k and n==k-z
        rows.add((d,k,z,m,n,r))
    assert sorted(rows)==[(6,4,2,4,2,0),(6,4,3,4,1,1),(7,5,3,5,2,0),(11,7,3,7,4,0)]
    print("Violating cut rows (d,k,z,m,n,r)",sorted(rows))
    # For a triple witness check q=b+r in the two uncrossings.
    for x,y in product((3,4,8),repeat=2):
        # closed new sets cost >=8, others >=4
        if x+y >= 16-4*((x==3)+(y==3)):
            assert x==y==8
    # Single constraint: an R crossing either stays on the union
    # (lower bounds 4+4), stays on intersection (8+0), or disappears.
    assert 3+4 < min(4+4,8+0) and 4+4 < 8+4

def links():
    T=set(range(6))
    pairs=[{i,i+1} for i in (0,2,4)]
    choices=[set(t) for t in product(*pairs)]
    groups=[[set(x) for x in product(P,B)] for P,B in combinations(pairs,2)]
    counts=Counter()
    for reps in product(*[[set()]+g for g in groups]):
        if any(A&B for A,B in combinations(reps,2)):
            continue
        valid=[A for A in choices if all(not R or len(A&R)==1 for R in reps)]
        m=sum(bool(R) for R in reps)
        assert len(valid)==[8,4,2,2][m]
        assert all(T-A in valid for A in valid)
        for s in (r for r in reps if r):
            for a in valid:
                assert len(s&a)==1 and len(T-(s|a))==2
                assert not any(R and (R<=T-(s|a) or {i^1 for i in R}<=T-(s|a)) for R in reps)
        counts[m]+=1
    both={frozenset(A&B) for A,B in combinations(choices,2) if len(A&B)==2}
    missing={frozenset(T-(A|B)) for A,B in combinations(choices,2) if len(A&B)==2}
    assert both==missing and len(both)==12
    print("Disjoint representatives by number of constrained link pairs",dict(sorted(counts.items())))
    for t in T:
        co=[T-{t,i} for i in T-{t,t^1}]
        assert len(co)==4 and all(len(A&B)==3 and A|B==T-{t} for A,B in combinations(co,2))
    options=[]
    for b,x,y in product(range(3,9),range(2,9),range(2,9)):
        free=8-b-x-y
        if free>=0 and not (x==y==2 and free<2):
            options.append((b,x,y))
    assert set(options)=={(3,2,3),(3,3,2)}
    print("Possible half-boundaries in the one-restriction case",options)

def walks():
    for x in range(5):
        assert 2**x>=max(1+x,2*x,4*x-4,8*x-16)
    tests=0
    for d,lo,hi,s,t in ((10,12,12,6,34),(11,13,29,6,34),(11,29,39,-36,98),(12,16,26,6,34)):
        for n in range(lo,hi+1):
            assert s+t*Q(3*(n-d),3*n-d)>n
            tests+=1
    print("Exact walk inequality checks",tests)

V=range(16)
def wt(x):
    return bin(x).count("1")
def h(x,y):
    return wt(x^y)
def spans(H):
    return all(len({x>>i&1 for x in H})==2 for i in range(4))

def projections():
    types=Counter()
    for n in range(2,6):
        for H in combinations(V,n):
            if not spans(H) or any(spans(set(H)-{x}) for x in H):
                continue
            assert n<=4
            if n==2:
                assert h(*H)==4
            else:
                mask=sum((sum(x>>i&1 for x in H)>n/2)<<i for i in range(4))
                assert sorted(wt(x^mask) for x in H)==([1,1,2] if n==3 else [1]*4)
            types[n]+=1
    print("Minimal families of cube labels",dict(types))
    # Each tree vertex is a tuple of branch numbers on its path from O.
    def dist(a,b):
        i=0
        while i<min(len(a),len(b)) and a[i]==b[i]:
            i+=1
        return len(a)+len(b)-2*i
    for star in (False,True):
        fixed={1:(1,),2:(2,)}
        fixed.update({4:(4,),8:(8,)} if star else {12:(3,4)})
        for mask in V:
            T={x^mask for x in V if wt(x)==2}
            f=fixed.copy()
            if mask in (0,15):
                for v in V:
                    f.setdefault(v,(3,) if not star and h(v,12)==1 else ())
                for x in T-set(fixed):
                    assert f[x]==()
                    tight=[y for y in V if x!=y and h(x,y)==dist(f[x],f[y])]
                    assert len({f[y][0] for y in tight})<=2
                    assert all(h(x,y)>=2 and f[y]==() for y in T-set(fixed)-{x})
            else:
                if star:
                    f[next(x for x in T if wt(x)>=3)]=(5,)
                elif wt(mask)%2:
                    f[next(x for x in T if x in (7,11))]=(5,)
                else:
                    assert 15 in T
                    f[15]=(3,5)
                nodes={a[:i] for a in f.values() for i in range(len(a)+1)}
                for v in V:
                    if v not in f:
                        f[v]=next(d for d in sorted(nodes) if all(dist(d,p)<=h(v,w) for w,p in f.items()))
            assert all(dist(f[u],f[v])<=h(u,v) for u,v in combinations(V,2))
    print("All 32 normalized tree maps passed")

def trial(seed):
    # Six 7-cycles, one direct link per pair, random remaining perfect matching.
    # No claim that these examples have minimum oddness six or high connectivity.
    rng=Random(seed)
    F=[(7*i+j,7*i+(j+1)%7) for i in range(6) for j in range(7)]
    N=F[1::7]+F[3::7]+F[5::7]
    L=[(i,i+7) for i in (0,14,28)]
    W=[x for x in range(42) if x%7]
    while True:
        rng.shuffle(W)
        M0=list(zip(W[::2],W[1::2]))
        if not any(e in F or e[::-1] in F for e in M0):
            break
    adjacency=[[] for _ in range(42)]
    for i,j in M0+N:
        adjacency[i].append(j)
        adjacency[j].append(i)
    sign={}
    for x in W:
        if x in sign:
            continue
        sign[x]=rng.choice((-1,1))
        queue=deque([x])
        while queue:
            u=queue.popleft()
            for v in adjacency[u]:
                if v not in sign:
                    sign[v]=-sign[u]
                    queue.append(v)
                assert sign[v]==-sign[u]
    count=0
    for modes in product((-1,1),repeat=3):
        for (x,y),s in zip(L,modes):
            sign[x],sign[y]=s,-s
        edges=F+[(x,y) if sign[x]>0 else (y,x) for x,y in M0+L]
        # Integral augmentation with a super-source and super-sink.
        cap=[[0]*44 for _ in range(44)]
        for x,y in edges:
            cap[x][y]=3
        for x in range(42):
            if sign[x]<0:
                cap[42][x]=1
            else:
                cap[x][43]=1
        for _ in range(21):
            prev={42:None}
            queue=deque([42])
            while queue and 43 not in prev:
                x=queue.popleft()
                for y,z in enumerate(cap[x]):
                    if z>0 and y not in prev:
                        prev[y]=x
                        queue.append(y)
            if 43 not in prev:
                break
            y=43
            while y!=42:
                x=prev[y]
                cap[x][y]-=1
                cap[y][x]+=1
                y=x
        else:
            balance=[0]*42
            for x,y in edges:
                value=4-cap[x][y]
                assert 1<=value<=4
                balance[x]+=value
                balance[y]-=value
            assert not any(balance)
            count+=1
    return count

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable assertions")
    cuts()
    links()
    walks()
    projections()
    histogram=Counter(trial(s) for s in range(80))
    print("Test graphs by number of verified flows among eight choices",dict(sorted(histogram.items())))
    print("Finite checks completed. These checks do not prove the general statements.")
