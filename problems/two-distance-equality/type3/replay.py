"""Independent arithmetic audit of the dimension-24 four-point argument.

Only the JSON arrays are shared with the original implementation. Work
directly with scaled inner products, canonicalized by sorting signed
vertex records. Every dual row is consumed once. Run under Python 3.9+
with assertions enabled. Checks 300.
"""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import permutations, product
from json import loads
from math import prod
from pathlib import Path

N=300
DATA=Path(__file__).resolve().parent
CASES=((295,151,171,5022),(291,141,145,4943),(291,146,150,4943),
       (291,151,152,4943),(293,137,145,5007),(293,146,150,5007),
       (293,151,165,5007),(296,131,150,5070),(296,151,165,5070),
       (296,166,210,5070),(296,211,276,5070),(289,147,148,4870),
       (290,143,145,4924),(290,146,150,4924),(292,141,145,4966),
       (292,146,150,4966),(292,151,154,4966),(295,138,150,5022))

def elementary():
    assert F(30)*F(13,2)/(F(3,2)**2)<135
    assert F(30)*4<137
    assert 160-3*((256-160)//12)==136
    # For R=9/2 express the disagreement indicator via a lower polynomial.
    for i,j in product([-3,-1,1,3],repeat=2):
        u=F(i,2);v=F(j,2);z=(u-v)**2
        assert z-(z*z-z)/6-int(u*u!=v*v)<=int(u*v<0)
    def dissent(a,b):
        x=(27-a*a)/F(6);y=(27-b*b)/F(6)
        lower=[]
        for d in [4,6]:
            vv=d-(a-b)**2/F(6)
            if 9*vv**2<30*vv: continue
            t=(x+y-vv)/2
            # 1_{u^2 != v^2}=(u^2-v^2)^2/4.
            unequal=(9*(x*x+y*y)-6*x*y-12*t*t)/4
            delta=35*vv-3*vv*vv/2-unequal
            assert int(delta)==delta
            lower.append(int(delta))
        return min(lower)
    weights=[dissent(i,j) for i,j in [(0,0),(2,2),(-2,-2),(2,-2),(0,-2),(0,2)]]
    assert weights==[74,82,82,70,66,66]
    W={k:[] for k,*_ in CASES}
    maxe=[0]*3
    for a in range(3):
        assert int(N*F(23,50))==138
        for e in range(138+2*a):
            n0=139-2*a+e
            # Minimize over endpoint-compatible compositions.
            def costs():
                for plus in range((e if a<2 else 0)+1):
                    for minus in range((e-plus if a==0 else 0)+1):
                        zero=e-plus-minus
                        yield (37*zero*(zero-1)+41*plus*(plus-1)+41*minus*(minus-1)
                               +70*plus*minus+66*zero*(plus+minus))
            cost=min(costs())
            M=N-a-e
            for n in range(n0,min(M,276)+1):
                if cost>(276-n)*(e//2)*((e+1)//2):continue
                maxe[a]=max(maxe[a],e)
                h=M-n
                diff=9*e+3*e*(e-1)+2*n*e+4*h*e
                if a==1: diff+=3-2*h
                sum2=F(N**2-diff,2)
                r=max(k for k in W if k<=M)
                single=F(5*n+7*h,2)
                q=(single*r/M+(sum2-single)*r*(r-1)/(M*(M-1)))/(r*r)
                W[r].append((n-M+r,n,q))
                for nr in range(n-M+r,n+1):
                    assert any(r==k and l<=nr<=u and 10000*q<=b for k,l,u,b in CASES)
    assert maxe==[10,10,8]
    for r,rows in W.items():
        print(r,len(rows),min(a for a,b,c in rows),max(b for a,b,c in rows),max(c for a,b,c in rows))

FSET=(0,2); SAMPLE=(0,1,-1); TYPES=SAMPLE+(2,)
def diag(c):return 15 if c in FSET else 20

def dots(i,j):
    if i in FSET and j in FSET:return (3,-3)
    if i in FSET or j in FSET:return (6,0,-6) if 2 in (i,j) else (6,0)
    return (9-i*j,3-i*j)

def cols(t,i):return product(*(dots(j,i) for j in t))

def matrix(t,g):
    k=len(t)
    M=[[diag(c)*int(i==j) for i in range(k)] for j,c in enumerate(t)]
    h=iter(g)
    for b in range(k):
        for a in range(b):
            M[b][a]=M[a][b]=next(h)
    assert next(h,None) is None
    return M

@lru_cache(None)
def actions(t):
    keys=[]
    for sig in [-1,1]:
        new=tuple(i*sig if abs(i)==1 else i for i in t)
        for p in permutations(range(len(t))):
            y=tuple(TYPES.index(new[i]) for i in p)
            if tuple(sorted(y))!=y or y.count(2)>y.count(1):continue
            for o in product(*([1,-1] if t[i]==2 else [1] for i in p)):
                keys.append((y,p,o))
    return keys

@lru_cache(None)
def canonical(t,g):
    M=matrix(t,g)
    return min((y,tuple(-o[i]*o[j]*M[p[i]][p[j]]
                        for j in range(len(t)) for i in range(j))) for y,p,o in actions(t))

@lru_cache(None)
def full(k,base=TYPES):
    if k==0:return [((),())]
    return [(t+(i,),g+c) for t,g in full(k-1,base) for i in base for c in cols(t,i)]

@lru_cache(None)
def reps():
    buckets=[]
    for k in range(5):
        orbit=Counter(canonical(t,g) for t,g in full(k))
        buckets.append([(tuple(TYPES[z] for z in t),tuple(-z for z in g)) for t,g in sorted(orbit)])
    assert list(map(len,buckets))==[1,3,12,66,544]
    return buckets

def extend(t,g,i,u):return t+(i,),g+u
def read(a):
    y=next(a)
    assert type(y) is int
    return y

def verify(case):
    m,lo,hi,b=CASES[case]
    eq,le,Q=loads((DATA/('certificate%d.json'%case)).read_text())
    assert all(type(x) is int and x>=0 for x in le)
    E=iter(eq);L=iter(le); PSD=iter(Q)
    def qgram(n):
        M=next(PSD)
        assert all(len(r)==n and all(type(x) is int for x in r) for r in M)
        return [[sum(r[i]*r[j] for r in M) for j in range(n)] for i in range(n)]
    z=Counter()
    for levels in reps()[1:]:
        for t,g in levels:
            z[canonical(t,g)]-=read(L)
    # Collapse both count equations and both cardinality inequalities.
    for levels in reps()[:4]:
        for t,g in levels:
            v=canonical(t,g); n=t.count(0)
            a=read(E); c=read(E); upper=read(L); lower=read(L)
            z[v]-=F((m-len(t)+t.count(2))*a+(276-n-t.count(2))*c+
                    upper*(hi-n)-lower*(lo-n),m)
            B=matrix(t,g)
            deg=[]
            for powers in product(*(range(2 if i in FSET else 3) for i in t)):
                I=tuple(i for i,p in enumerate(powers) for _ in range(p))
                if len(I) not in [2,4]:continue
                f=read(E)
                if len(I)==2:
                    fullsum=180*B[I[0]][I[1]]
                else:
                    fullsum=0
                    for j in range(1,4):
                        h,k=[I[l] for l in range(1,4) if l!=j]
                        fullsum+=108*B[I[0]][I[j]]*B[h][k]
                removed=sum(prod(B[i][j] for j in I) for i,x in enumerate(t) if x in FSET)
                z[v]-=F(f*(fullsum-removed),m)
                deg.append((I,f))
            for i in TYPES:
                for u in cols(t,i):
                    y=a*int(i in SAMPLE)+(upper-lower)*int(i==0)
                    if i in FSET:y+=c+sum(f*prod(u[j] for j in I) for I,f in deg)
                    z[canonical(*extend(t,g,i,u))]+=y
    # Compute the orthogonal projection by Gram--Schmidt.
    for r in range(3):
        D=23-r
        for t,g in reps()[r]:
            A=matrix(t,g)
            def projected(u,v,w):
                s=F(w)
                if r:s-=F(u[0]*v[0],A[0][0])
                if r==2:
                    h=F(A[0][1],A[0][0]); d=A[1][1]-h*A[0][1]
                    assert d>0
                    s-=(u[1]-h*u[0])*(v[1]-h*v[0])/d
                return s
            for l in [0,1,2]:
                # An unused-line cell appears in the compressed principal
                # submatrix iff its first nonzero dot is positive or its
                # dots are all zero and its kernel is even.
                cells=[]
                for i in TYPES:
                    for x in cols(t,i):
                        first=next((u for u in x if u),0)
                        if i==2 and (first<0 or not first and l==1):continue
                        cells.append((i,x))
                H=qgram(len(cells)); idx={v:i for i,v in enumerate(cells)}
                for p,(i,x) in enumerate(cells):
                    x2=projected(x,x,diag(i))
                    assert x2>0
                    # Same label twice. Sum both orientations explicitly.
                    y=0
                    for sign in ([1,-1] if i==2 else [1]):
                        q=idx.get((i,tuple(sign*u for u in x)))
                        if q is None:continue
                        y+=H[p][q]*[1,sign*x2,(D-1)*x2*x2][l]
                    z[canonical(*extend(t,g,i,x))]-=F(y,m*(2 if i==2 else 1))
                    for q,(j,y) in enumerate(cells):
                        y2=projected(y,y,diag(j))
                        for w in dots(i,j):
                            inner=projected(x,y,w)
                            f=[1,inner,D*inner*inner-x2*y2][l]
                            z[canonical(t+(i,j),g+x+y+(w,))]-=f*H[p][q]
    cells=[(i,j,k) for i in SAMPLE for j in SAMPLE for k in
           ((diag(i),) if i==j else ())+dots(i,j)]
    assert len(cells)==21
    C={v:i for i,v in enumerate(cells)}
    H=[qgram(21) for _ in range(4)]
    dual=[(read(L),read(L)) for _ in range(21)]
    assert next(E,None) is None and next(L,None) is None and next(PSD,None) is None
    # Pair-cell matrices, allowing all repetitions. Enumerate surjections
    # from four ordered draws to k labelled vertices. Sort each image by
    # first occurrence so each ordered sample appears once only.
    for k in range(1,5):
        pows=m**(4-k)
        orders=[p for p in product(range(k),repeat=4)
                if tuple(dict.fromkeys(p))==tuple(range(k))]
        for t,g in full(k,SAMPLE):
            M=matrix(t,g); v=canonical(t,g)
            for i,j,u,vv in orders:
                left=C[t[i],t[j],M[i][j]];right=C[t[u],t[vv],M[u][vv]]
                kernels=[1,M[i][u],23*M[i][u]**2-M[i][i]*M[u][u],
                         23*M[i][u]*M[j][vv]-M[i][j]*M[u][vv]]
                value=-sum(B[left][right]*x for B,x in zip(H,kernels))
                value+=dual[right][0]*(F(M[i][j]+t[i]*t[j],6)-F(b,10000))
                value+=dual[right][1]*F((m*int(t[i]==0)-lo)*(m*int(t[j]==0)-hi),m*m)
                z[v]+=value/pows
    assert len(z)==626
    a=z.pop(((),()))
    assert a>0
    lb=a+sum(min([0]+[v for (t,g),v in z.items() if len(t)==l])*2**l for l in range(1,5))
    lb0=a+30*min(0,min(z.values()))
    print(case,'bounds in ppm',10**6*lb//a,10**6*lb0//a,flush=True)
    assert lb>=lb0>0
    assert all(isinstance(v,(int,F)) for v in z.values())

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Run with assertions.')
    elementary()
    for case in range(len(CASES)):verify(case)
