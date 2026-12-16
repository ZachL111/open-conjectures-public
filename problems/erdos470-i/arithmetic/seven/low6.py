"""Endpoint sieve for small strictly positive deficiencies on six bases."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from six import bases
from math import gcd

def run(k,K):
    calls=[0]*(k+1)
    result=set()
    def visit(m,s,h,g,p0,live,r,fixed):
        if gcd(m,fixed)>K:return
        calls[r]+=1
        assert m.bit_length()<600,(m,s,h,g,p0,live,r)
        d=2*m-s
        D=2*g-h
        if d<=0 or (m*p0*D>g*(2*r*m+K) if r else m*D>K*g):
            return
        if r==0:
            if d<=K:result.add((m,d))
            if not live:return
            if len(live)==1:
                w,p=live[0]
                a=m//(w//p)
                b=s//((w-1)//(p-1))
                z=2*a*(p-1)-b*p
                assert z
                for l in range(1,K+1):
                    x,t=divmod(l*(p-1)-b,z)
                    if t or x<w//p:continue
                    y=x
                    while y%p==0:y//=p
                    if y==1:result.add((x*a,l))
                return
        if r and D>0:
            lo=max(p0,s//d+1)
            hi=(g*(2*r*m+K))//(m*D)
            if lo>hi:return
        if live:
            w,p=min(live)
            if not r or D<=0 or (r==1 and hi-lo>8) or (r>1 and w*d<18*m):
                a=(w-1)//(p-1)
                rest=tuple(x for x in live if x[1]!=p)
                visit(m,s,h//p*a,g//(p-1)*(w//p),p0,rest,r,fixed*a)
                visit(m*p,s//a*(p*a+1),h,g,p0,rest+((w*p,p),),r,fixed)
                return
        assert r and D>0
        assert hi<=5000000 or hi-lo<=10000,(m,s,h,g,lo,hi,r,live)
        for q in bases(lo,hi):
            if q>5_000_000 and pow(2,q-1,q)!=1:continue
            visit(m*q,s*(q+1),h*q,g*(q-1),q+2,live+((q*q,q),),r-1,fixed)
    visit(1,1,1,1,3,(),k,1)
    print(k,K,calls,sorted(result),flush=True)
    return result

if __name__=='__main__':
    for k,K in ((3,17),(4,17),(5,29),(6,9)):
        run(k,K)
