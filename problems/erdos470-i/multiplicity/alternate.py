"""Second enumeration by exact prime powers and shifted pair coordinates."""
from collections import Counter
from math import gcd,isqrt
from bisect import bisect_left
if not __debug__:
    raise RuntimeError("Enable assertions.")

P=[3]
for x in range(5,1000000,2):
    for p in P:
        if p*p>x:
            P.append(x)
            break
        if x%p==0:break
    else:
        raise RuntimeError("Prime generation exhausted the trial divisors.")

def hit(t,p,q,e):
    raise AssertionError((t,p,q,e))

def two(t,s,L):
    d=2*t-s
    h=6 if t%3==0 else 2
    L=max(L,s//d+1)
    L+=(1-L)%h
    A=h*(d*L-s)
    B=d*h*h
    g=gcd(A,B)
    for e in (2,-2):
        K=s*(2*L+1)-d*L*L-e
        if K<A or K%g:continue
        stats['tails']+=1
        M=B//g
        T=1+isqrt(K//(B*M))
        # x small
        for x in range(T):
            if 2*A*x+B*x*x>=K:break
            stats['x']+=1
            y,rem=divmod(K-A*x,A+B*x)
            if not rem:hit(t,L+h*x,L+h*y,e)
        # both coordinates at least T
        upper=(K+B*T*T)//(A+B*T)
        if upper<=2*T:continue
        start=2*T+1
        start+=(pow(A//g,-1,M)*(K//g)-start)%M
        for z in range(start,upper+1,M):
            stats['z']+=1
            y=(K-A*z)//B
            disc=z*z-4*y
            if disc<=0:continue
            b=isqrt(disc)
            if b*b==disc and z-b>=2*T and not (z-b)%2:
                hit(t,L+h*((z-b)//2),L+h*((z+b)//2),e)

def enumerate_cases(t,s,k,j):
    stats['nodes']+=1
    d=2*t-s
    assert d>0
    # Test a final prime power, without requiring primality.
    for p in range(max(P[j],(s-2)//d)|1,(2*t+2)//d+1,2):
        if gcd(t,p)>1:continue
        x=t
        y=s
        for a in range(1,k+1):
            x*=p
            y=y*p+s
            if abs(y-2*x)==2:
                assert (t,p,a)==(1,3,1),(t,p,a)
                stats['three']+=1
            if y>2*x+2:break
    if k==1:return
    if k==2:
        two(t,s,P[j])
        return
    low=max(P[j],s//d+1)
    high=(2*t*k+2)//d
    if high<low:return
    assert high<P[-1]
    j=bisect_left(P,low,j)
    while P[j]<=high:
        p=P[j]
        if p<400:
            n=2*(t*p-1)
            m=s*p
            assert j+k<=len(P)
            for q in P[j:j+k]:
                n*=q-1
                m*=q
            if m<=n:return
        j+=1
        x=1
        for a in range(1,k):
            x*=p
            y=(p*x-1)//(p-1)
            T=t*x
            S=s*y
            if S>=2*T:break
            if gcd(T,S)==1:enumerate_cases(T,S,k-a,j)
for p,k in [(3,11),(5,15),(7,25),(11,40),(13,50)]:
    stats=Counter()
    enumerate_cases(1,1,k,P.index(p))
    print(p,k,dict(stats),flush=True)
