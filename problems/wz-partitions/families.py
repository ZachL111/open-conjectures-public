"""The candidate partition families in Warnaar and Zudilin,
arXiv:2502.03993v2, pp. 5–6. Exclude (1), treated separately."""
parts=[(1,1),(2,1),(2,1,1),(3,2),(3,2,1),(4,2,1),(4,3,1),
       (5,3,1),(5,2,2),(4,3,2),(5,3,2),(6,4,1),(4,4,3),(3,2,2),(3,3,2),(6,3,2),(5,4,2)]


def family(lam,m,n,kind):
    k=sum(lam)
    if kind=='B':return [(k+1)*m,n],[*[r*m for r in lam],m-k*n,(k+1)*n]
    if kind=='C':return [(k+1)*m,(k+1)*n],[*[r*m for r in lam],m+k*n,n]
    raise ValueError(kind)


def blocks(a,b):
    pts=sorted(set([0,*a,*b]))
    for x,y in zip(pts,pts[1:]):
        d=sum(y<=t for t in b)-sum(y<=t for t in a)
        if d:yield x,y,d


def stats(lam,m,n,kind):
    a,b=family(lam,m,n,kind)
    N=max(a)
    v=(sum(t**3 for t in a)-sum(t**3 for t in b))/(36*N**3)
    s=(sum(t**2 for t in a)-sum(t**2 for t in b))/(2*N*N)
    z=list(blocks(a,b))
    assert max(y for x,y,d in z if d>0)<=min(x for x,y,d in z if d<0)
    assert min(d for x,y,d in z)==-1
    assert max(d for x,y,d in z)<=4
    assert sum(a)==sum(b)
    first=min(x for x,y,d in z if d<0)
    return v,s,first/N,sum((y-x)/N for x,y,d in z if d<0)


def admissible(lam):
    from fractions import Fraction as F
    k=sum(lam)
    return all(int((k+1)*a)-sum(int(t*a) for t in lam)>=int(a+F(k,k+1))
               for a in {F(j,d) for d in (*lam,k+1) for j in range(d)})


def coarsen(lam):
    return set(tuple(sorted((x+y,*(t for k,t in enumerate(lam) if k!=i and k!=j)),reverse=True))
               for i,x in enumerate(lam) for j,y in enumerate(lam) if i<j)


def partitions(k,bound=None):
    if k==0:
        yield ()
        return
    for j in range(min(k,bound or k),0,-1):
        for v in partitions(k-j,j):
            yield (j,*v)
