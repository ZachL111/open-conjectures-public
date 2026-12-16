"""Independent direct Gaussian and Laurent arithmetic for Guo-Wang §6.

Formulas transcribed from arXiv:1701.07016v2. The comparison uses their
(3.5), (3.6) with the single-node expansion derived in this directory.
"""
from functools import lru_cache
from itertools import product
from fractions import Fraction
from math import comb

if not __debug__:
    raise RuntimeError("Enable assertions")
cache=lru_cache(None)
one=(1,)


def bracket(n):
    assert n>0
    return (1,)*n


def add(a,b):
    out=list(a)+(max(len(b)-len(a),0))*[0]
    for i,x in enumerate(b):
        out[i]+=x
    return tuple(out)


def mul(*args):
    out=one
    for p in args:
        if not p:return ()
        if p==one:continue
        if out==one:out=p;continue
        v=[0]*(len(out)+len(p)-1)
        for i,x in enumerate(out):
            if x:
                for j,y in enumerate(p):
                    v[i+j]+=x*y
        out=tuple(v)
    return out


def quotient(a,b):
    assert b and b[-1]==1
    r=list(a)
    q=[0]*max(0,len(a)+1-len(b))
    for i in reversed(range(len(q))):
        c=q[i]=r[i+len(b)-1]
        if c:
            for j,x in enumerate(b):r[i+j]-=c*x
    assert not any(r)
    return tuple(q)


@cache
def gaussian(n,k):
    if k<0 or k>n:return ()
    if k in (0,n):return one
    return add(gaussian(n-1,k),(0,)*(n-k)+gaussian(n-1,k-1))


@cache
def fact(n):
    assert n>=0
    return mul(*(bracket(i) for i in range(1,n+1)))


def lsum(terms):
    terms=[(e,p) for e,p in terms if p]
    e0=min(e for e,p in terms)
    out=()
    for e,p in terms:out=add(out,(0,)*(e-e0)+p)
    assert out[0]!=0 and out[-1]!=0
    return e0,out


def direct(nodes,r,j,narayana=False):
    m=len(nodes)
    A=nodes[0];B=nodes[-1]
    edges=list(zip(nodes,nodes[1:]+nodes[:1]))
    den=mul(bracket(A),gaussian(A+B,A))
    if narayana:
        den=mul(den,*(bracket(a+b+1) for a,b in edges))
    def term(k):
        num=mul(bracket(2*k),*([bracket(k)]*(2*r)))
        for a,b in edges:
            if narayana:num=mul(num,gaussian(a+b+1,a+k),gaussian(a+b+1,a+k+1))
            else:num=mul(num,gaussian(a+b,a+k))
        return j*k*k-(r+1)*k,num
    e,p=lsum(term(k) for k in range(1,A+1))
    return e,p,den


@cache
def single(n,r,extra=False):
    assert not extra or r>=1
    # Complete homogeneous polynomials built by allowing another largest part.
    R=r-int(extra)
    H=[(0,one)]
    out=[]
    for s in range(min(R,n-1)+1):
        x=mul(bracket(s+1),bracket(s+1))
        V=[(0,one)]
        for t in range(1,R+1):
            e,w=V[t-1]
            V.append(lsum([(e-s-1,mul(w,x))]+H[t:t+1]))
        H=V
        e,p=H[R-s]
        out.append((e-n*(s+1+int(extra)),mul(p,fact(s+int(extra)),
                    *(bracket(i) for i in range(n-s,n)))))
    return lsum(out)


@cache
def expansion(nodes,r,j,extra=False):
    m=len(nodes)
    if (j==0 and m>1) or (j==1 and m==1):
        e,p=expansion(nodes,r,m-j,extra)
        deg=sum(a*b for a,b in zip(nodes,nodes[1:]))-nodes[0]-2*r
        if extra:deg-=nodes[-1]-1
        return deg-e-len(p)+1,p[::-1]
    if m==1:return single(nodes[0],r,extra)
    A,B=nodes[:2]
    out=[]
    for i in range(1,min(A,B)+1):
        e,p=expansion((i,)+nodes[2:],r,j-1,extra)
        coeff=gaussian(B+nodes[2],B-i) if m>2 else gaussian(B-int(extra),i-int(extra))
        out.append((e+i*i,mul(p,gaussian(A-1,i-1),coeff)))
    return lsum(out)


def test_S():
    count=strong=0
    for m in range(1,5):
        for nodes in product(range(1,13 if m==1 else 5),repeat=m):
            for r in range(7 if m==1 else 4):
                for j in range(-2,m+3):
                    e,p,d=direct(nodes,r,j)
                    q=quotient(p,d)
                    count+=1
                    if 0<=j<=m:
                        assert min(q)>=0 and (e,q)==expansion(nodes,r,j)
                    if r:
                        u=quotient(q,bracket(nodes[-1]))
                        strong+=1
                        if 0<=j<=m:
                            assert min(u)>=0 and (e,u)==expansion(nodes,r,j,True)
    print('6.3 direct cases',count,'extra divisor',strong)


@cache
def ballot(n,k):
    return quotient(mul(bracket(k),gaussian(2*n,n-k)),bracket(n))


def test_ballot():
    count=failures=0
    for m,n in product(range(1,6),repeat=2):
        A=mul(fact(m+n),fact(m),fact(n))
        B=mul(fact(2*m),fact(2*n))
        R=quotient(B,A)
        for s,t in product(range(1,4),repeat=2):
            for r in range((s+t+1)%2,4,2):
                l=(r+s+t+1)//2
                def part(k):
                    return mul((1,)+(0,)*(k-1)+(1,),*([bracket(k)]*r+
                                [ballot(m,k)]*s+[ballot(n,k)]*t))
                weights=[(k,part(k)) for k in range(1,m+1)]
                for j in range(-2,s+t+3):
                    e,p=lsum((j*k*k-l*k,w) for k,w in weights)
                    q=quotient(p,R)
                    count+=1
                    if 0<=j<=s+t:
                        if min(q)<0:failures+=1
                        if s==t==1:assert (e,q)==expansion((m,n),l-1,j,True)
    print('6.1 direct cases',count,'failures of positivity in range',failures)
    assert failures
    for h in range(2,33):
        A=mul((1,1),*([(1,0,1)]*(2*h-2)))
        q=quotient(add(one,(0,)*h+A),bracket(3))
        assert q[:2]==(1,-1)
        if h==2:assert q==(1,-1,1,1,0,1)
    print('6.1 family through h=32, h=2 coefficients', (1,-1,1,1,0,1))


def test_narayana():
    count=0
    for n,m,r in product(range(1,7),range(1,4),range(4)):
        for j in range(-2,2*m+3):
            e,p,d=direct((n,)*m,r,j,True)
            q=quotient(p,d)
            count+=1
            if 0<=j<=2*m:assert min(q)>=0
    print('6.2 direct cases',count)
    for n in range(1,31):
        e,p,d=direct((n,1),0,0,True)
        assert e==-1 and mul(p,bracket(2),bracket(3))==mul(d,bracket(n+2),bracket(n+1))
        if n%3==0:
            assert sum(p)%sum(d)
            # Divisibility by 1+q+q² is equivalent to equal residue sums.
            assert len({sum(d[i::3]) for i in range(3)})==1
            assert len({sum(p[i::3]) for i in range(3)})!=1
    # Separate exact substitution at q=1 with original summation range.
    n=3
    B=lambda h,k:comb(h,k) if 0<=k<=h else 0
    v=Fraction(sum(2*k*B(5,n+k)*B(5,n+k+1)*B(5,1+k)*B(5,2+k)
                   for k in range(1,n+1)),n*B(n+1,n)*5**2)
    assert v==Fraction(10,3)
    print('6.4 family through N=30, N=3 at one',v)


if __name__=='__main__':
    test_S()
    test_ballot()
    test_narayana()
