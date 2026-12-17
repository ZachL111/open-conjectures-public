"""Exact two-sided enumeration of odd |sigma(n)-2n|=2 by total prime budget."""
from math import gcd, isqrt, prod
from bisect import bisect_left
from collections import Counter

if not __debug__:
    raise RuntimeError('Assertions are required.')
B=1100000
flags = bytearray(b'\x01')*B
flags[:2] = b'\x00\x00'
for p in range(2,isqrt(B-1)+1):
    if flags[p]:flags[p*p::p] = b'\x00'*len(flags[p*p::p])
P=[p for p in range(3,B,2) if flags[p]]

def report(t,p,q,sign):
    raise ArithmeticError((t,p,q,sign))

def pairs(t,s,d,lo,E):
    g=gcd(s,d)
    assert g in (1,2)
    h=2*s*t-d*E
    if h<=0:return
    hi=(s+isqrt(h))//d
    if lo>hi:return
    counts['pair']+=1
    counts['raw']+=hi-lo+1
    M=d//g
    cut=min(hi+1,lo+1+isqrt(h//(d*d*M)))
    lower=lo | 1
    counts['direct']+=len(range(lower,cut,2))
    for p in range(lower,cut,2):
        q,b=divmod(s*(p+1)-E,d*p-s)
        if b==0 and q>p and q%2:report(t,p,q,E)
    if cut>hi:return
    upper=cut+(s*(cut+1)-E)//(d*cut-s)
    base=2*cut+1
    if upper<base:return
    C=(E//g*pow(s//g,-1,M)-1-base)%M + base
    counts['sums']+=len(range(C,upper+1,M))
    for V in range(C,upper+1,M):
        w=(s*(V+1)-E)//d
        Delta=V*V-4*w
        if Delta<=0: continue
        b=isqrt(Delta)
        if b*b!=Delta or (V+b)%2: continue
        p=(V-b)//2
        q=V-p
        if cut<=p<q and p%2 and q%2: report(t,p,q,E)

def visit(t,s,j,r):
    counts['nodes']+=1
    d=2*t-s
    assert d>0
    p0=P[j]
    first=max(p0,(s-2+d-1)//d)
    last=2*t//d+1
    for q in range(first|1,last+1,2):
        e=2*t-d*q
        # e*sig(q^(a-1)) = d + E
        if e<0 and d>1:continue
        if e==0:
            assert d!=2 or t%q==0
            continue
        v=1
        for a in range(1,r+1):
            y=e*v-d
            if abs(y)==2 and gcd(t,q)==1:
                assert (t,q,a,y)==(1,3,1,-2),(t,q,a,y)
                counts['three']+=1
            if abs(e)*v>=d+2:break
            v=v*q+1
    if r==1:return
    lo=max(p0,s//d+1)
    hi=(2*t*r+2)//d
    if lo>hi:return
    if r==2:
        for E in (-2,2):pairs(t,s,d,lo,E)
        return
    assert hi < B and j<len(P)
    j=bisect_left(P,lo,j)
    while P[j]<=hi:
        p=P[j]
        if p<1000:
            z=P[j:j+r]
            assert len(z)==r
            if s*p*prod(z) <= 2*(t*p-1)*prod(x-1 for x in z): return
        j+=1
        if s%p==0:continue
        x=t;v=1
        for a in range(1,r):
            v=v*p+1;x*=p
            if s*v>=2*x:break
            if gcd(t,v)==1:visit(x,s*v,j,r-a)
for p,k in [(3,11),(5,15),(7,25),(11,40),(13,50)]:
    counts=Counter()
    visit(1,1,P.index(p),k)
    print(p,k,dict(counts),flush=True)
