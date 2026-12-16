"""Lower polynomials for first differences at fixed k, using integer arithmetic."""
from math import comb, factorial, gcd, lcm
from functools import lru_cache
import sys

if not __debug__:raise RuntimeError('Enable assertions')


def trim(p):
    while p and not p[-1]:p.pop()
    return p


def shifted(a,b,t=0,c=1):
    if not b:return a
    r=a+[0]*max(0,t+len(b)-len(a))
    for j,v in enumerate(b,t):r[j]+=v*c
    return trim(r)


def multiply(a,b):
    if len(a)>len(b):a,b=b,a
    if not a:return []
    out=[0]*(len(a)+len(b)-1)
    for i,v in enumerate(a):
        if v:
            for j,w in enumerate(b,i):out[j]+=v*w
    return trim(out)


def power(p,h):
    a=[1]
    for _ in range(h):a=multiply(a,p)
    return a


def divide(p,d):
    assert abs(d[-1])==1
    r=p[:]
    z=[0]*(len(p)-len(d)+1)
    nz=[(j,a) for j,a in enumerate(d) if a]
    for i in range(len(z)-1,-1,-1):
        c=r[i+len(d)-1]*d[-1]
        if not c:continue
        z[i]=c
        for j,a in nz:r[i+j]-=a*c
    r=trim(r)
    assert len(r)<len(d)
    return z,r


def rem(p,d):
    return divide(p,d)[1]


def exact(p,d):
    a,b=divide(p,d)
    assert not b
    return a


@lru_cache(None)
def cyclo(d):
    p=[1]+[0]*(d-1)+[-1]
    for j in range(1,d):
        if not d%j:p=exact(p,cyclo(j))
    return p


def inverse(E,d,h):
    # Invert E modulo Phi_d, then lift to Phi_d^h.
    base=cyclo(d)
    a=rem(E,base)
    w=[1]
    for v in range(2,d):
        if gcd(v,d)!=1:continue
        b=[0]*d
        for i,c in enumerate(a):b[(i*v)%d]+=c
        w=rem(multiply(w,b),base)
    den,=rem(multiply(a,w),base)
    steps=1
    while steps<h:
        steps=min(h,steps*2)
        p=power(base,steps)
        w=rem(multiply(w,shifted([2*den],rem(multiply(rem(E,p),w),p),0,-1)),p)
        den*=den
        g=gcd(*w,den)
        w=[v//g for v in w]
        den//=g
    assert den>0
    return w,den


@lru_cache(None)
def basis(d,h,a):
    # (h-1)! d^(h-1) binom((y-a)/d+h-1,h-1)
    p=[1]
    for j in range(1,h):p=multiply(p,[j*d-a,1])
    return p


def components(k):
    cx=3*k//2
    N=[[1]]+[[] for i in range(cx)]
    D=[1]
    for j in range(1,k+1):
        if j>=2:D=shifted(D,D,j,-1)
        for c in range(cx,0,-1):
            N[c]=shifted(N[c],N[c-1],j)
        for c in range(cx,1,-1):
            N[c]=shifted(N[c],N[c-2],2*j-1,-1)
    return D,N


def polynomials(k):
    D,N=components(k)
    lower=[[min([0]+divide(p,D)[0])] for p in N]
    scale=1
    for d in range(1,k+1):
        h=k//d-(d==1)
        b=power(cyclo(d),h)
        E=exact(D,b)
        r,den=inverse(E,d,h)
        assert rem(multiply(rem(E,b),r),b)==[den]
        J=exact(power([1]+[0]*(d-1)+[-1],h),b)
        div=den*factorial(h-1)*d**(h-1)
        new=lcm(scale,div)
        for i,p in enumerate(N):
            n=multiply(J,rem(multiply(rem(p,b),r),b))
            assert len(n)<=d*h
            rows=[]
            for a in range(d):
                row=[0]*h
                for j in range(a,len(n),d):
                    for t,v in enumerate(basis(d,h,j)):row[t]+=v*n[j]
                rows.append(row)
            vals=[min(x) for x in zip(*rows)]
            lower[i]=shifted([v*(new//scale) for v in lower[i]],vals,0,new//div)
        scale=new
    return scale,lower


def threshold(v):
    # least lower endpoint passing the Horner test
    if not any(v):return 0
    assert trim(v[:])[-1]>0
    def check(n):
        x=0
        for a in reversed(v):
            x=x*n+a
            if x<0:return False
        return True
    a,b=0,1
    while not check(b):a,b=b,b*2
    while b-a>1:
        t=(a+b)//2
        if check(t):b=t
        else:a=t
    return b


def residual(k):
    V=k*k//2
    a=[1]+[0]*V
    for j in range(1,k+1):
        for b in (j,2*j-1):
            for i in range(V,b-1,-1):a[i]+=a[i-b]
        for i in range(j,V+1):a[i]+=a[i-j]
    return a[V]


def evaluate(k,A,scale):
    d=k-2
    # shell homogenization and central evaluation
    top=(0,0,0)
    for s in range(1,(3*k+1)//2):
        den=1 if s+1<=3*k//2 else 2
        rows=[[] for _ in range(d+1)]
        for j in range(d+1):
            a=[sum(A[c][j]*(s-c)**(j-e) for c in range(s+1))*
               comb(j,e)*den**(j-e) for e in range(j+1)]
            # multiply by 2^d and scale down den^j
            for i in range(d+1):
                rows[i].append((2**d//den**j)*sum(
                    a[e]*comb(d-e,i-e) for e in range(min(i,j)+1)))
        for i,row in enumerate(rows):top=max(top,(threshold(row),s,i))
    M=[[comb(j,r)*2**(d-j)*sum(A[c][j]*(3*k-2*c)**r for c in range(len(A)))
        for j in range(r,d+1)] for r in range(d+1)]
    M[0][0]-=scale*residual(k)*2**d
    for R in range(k*k+1):
        v=[]
        for p in M:
            a=0
            for z in reversed(p):a=a*R+z
            v.append(a)
        top=max(top,(threshold(v),-1,R))
    return top


def run(k):
    scale,lower=polynomials(k)
    lower=[p+[0]*(k-1-len(p)) for p in lower]
    top=evaluate(k,lower,scale)
    if 5<=k<=49:assert top[0]<=57
    print(k,*top,flush=True)


if __name__=='__main__':
    for k in range(int(sys.argv[1]),int(sys.argv[2])+1):
        run(k)
