"""Exact arithmetic proof for odd |sigma(n)-2n|=2, with special restrictions.

The tree uses independent primality, coprimality and ratio tests. The
idea of splitting an exponent ray has a precedent in grp06/excess630,
cited in notes.md. This implementation and target-specific tests are new.
"""
from math import gcd, isqrt
from bisect import bisect_left
from sys import argv
if not __debug__:raise RuntimeError("Enable assertions")

def primes(K):
    a=bytearray([1])*(K+1)
    for p in range(2,isqrt(K)+1):
        if a[p]:
            a[p*p:K+1:p]=bytes((K-p*p)//p+1)
    return [p for p in range(3,K+1,2) if a[p]]

K=5000000
ps=primes(K)

hits=[]

def exact(n,s,pr):
    if abs(s-2*n)==2:
        hits.append((n,s-2*n))
        print('HIT',n,s-2*n,pr,flush=True)

def search(k,first=3,cap=0):
    nodes=[0]*(k+1)
    maxq=[0]*(k+1)
    fixed=0
    endings=0
    checks=0
    # n, s refer to current minimum exponents. C/D bounds the
    # prefix ratio sigma(x)/(2x) from above with infinite ray tails.
    # rad is the product of assigned bases, sig the fixed sigma factors.
    def f(n,s,C,D,rad,sig,rays,pr,r):
        nonlocal fixed,endings,checks
        nodes[r]+=1
        p0=pr[-1]+2 if pr else first
        if r==0:
            if s>2*n+2 or (D-C)*n>D:return
            if len(rays)==0:
                exact(n,s,pr)
                return
            if len(rays)==1:
                # Solve the equation exactly in x=p**e.
                endings+=1
                v,p=rays[0]
                m=n//(v//p)
                a=s//((v-1)//(p-1))
                z=p*a-2*m*(p-1)
                if z==0:
                    assert a!=2*(p-1)
                    return
                for b in (-2,2):
                    x,rem=divmod(a+b*(p-1),z)
                    if not rem and x>=v//p:
                        checks+=1
                        xx=x
                        while xx%p==0:xx//=p
                        if xx==1:exact(m*x,a*((p*x-1)//(p-1)),pr)
                return
        elif s>=2*n or ((D-C)*n*p0>D*(r*n+1)):return
        if rays:
            v,p=min(rays)
            # Thresholds choose a partition of the unexplored domain.
            if r==0 or D<=C or v*(2*n-s)<20*n or (r==1 and v*(2*n-s)**2<3*n*n):
                R=tuple(x for x in rays if x[1]!=p)
                a=(v-1)//(p-1)
                if gcd(a,rad)==1:
                    fixed+=1
                    f(n,s,(C//p)*a,(D//(p-1))*(v//p),rad,sig*a,R,pr,r)
                # cap=3 requires that the first three exponents are <=3.
                # The final direct solve still allows arbitrary exponents.
                if not cap or p in pr[cap:] or v<=p**3:
                    f(n*p,(s//a)*(p*a+1),C,D,rad,sig,R+((v*p,p),),pr,r)
                return
        assert r>0 and D>C
        lo=max(p0,(2*n-3)//(2*n-s))
        hi=(r*n+1)*D//((D-C)*n)
        if lo>hi:return
        maxq[r]=max(maxq[r],hi)
        if hi>K:
            assert r==1 and hi-lo<20000, (n,s,C,D,rays,pr,r,lo,hi)
            # Safe superset of possible final primes.
            it=range(lo|1,hi+1,2)
        else:
            it=ps[bisect_left(ps,lo):bisect_left(ps,hi+1)]
        for q in it:
            if gcd(sig*rad,q)>1:continue
            f(n*q,s*(q+1),C*q,D*(q-1),rad*q,sig,rays+((q*q,q),),pr+(q,),r-1)
    f(1,1,1,2,1,1,(),(),k)
    print(k,nodes,maxq,fixed,endings,checks,flush=True)

if __name__ == '__main__':
    assert len(argv)==1
    for k in range(1,7):search(k)
    print('first three exponents at most three')
    search(7,cap=3)
    print('not divisible by three')
    for k in range(7,10):search(k,first=5)
    assert hits==[(3,-2)]
