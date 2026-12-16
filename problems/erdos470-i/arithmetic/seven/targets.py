"""Exact arithmetic descent for one certified excess at seven bases."""
from pathlib import Path
from math import gcd,isqrt,prod
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from prune import certify, attainable
from prune import D as MULT, qr
from six import small,bases

WHEEL=prod(small[:20])
def candidates(lo,hi):
    if hi<lo:return
    if hi<=5_000_000:
        yield from bases(lo,hi)
        return
    if hi-lo<50:
        for p in range(lo|1,hi+1,2):
            if p<=5_000_000 and p in bases(p,p) or p>5_000_000 and gcd(p,WHEEL)==1:
                yield p
        return
    assert hi<=5_000_000**2
    for start in range(lo|1,hi+1,2000000):
        end=min(start+1999998,hi)
        buf=bytearray([1])*((end-start)//2+1)
        for p in small:
            if p*p>end:break
            x=max(p*p,((start+p-1)//p)*p)
            if not x%2:x+=p
            if x<=end:
                buf[(x-start)//2::p]=bytes(1+(end-x)//(2*p))
        for i,v in enumerate(buf):
            if v:yield start+2*i

def check(e):
    counts=[0]*8
    seeds=0
    maxhi=0
    def visit(m,s,h,g,p0,live,r,f):
        nonlocal maxhi
        counts[r]+=1
        if counts[r]%10000000==0:
            print('progress',counts,p0,live,flush=True)
        d=2*m-s
        dd=2*g-h
        if d<=0:
            assert r or d!=-e,(e,m,s,p0,live)
            return
        if dd*p0>=2*g*r:return
        if not r and not live:return
        if r and dd>0:
            lo=max(p0,(s-e+d-1)//d if r==1 else s//d+1)
            hi=(2*g*r-1)//dd
            if lo>hi:return
        if live:
            w,p=min(live)
            if not r or dd<=0 or (r==1 and hi-lo>4) or (r>1 and w*d<18*m):
                j=(w-1)//(p-1)
                rem=tuple(x for x in live if x[1]!=p)
                if e%gcd(m,f*j)==0 and (not e%2 or qr(p,w//p,e)):
                    if not (attainable(gcd(MULT,m*(gcd(j,e)//gcd(m,gcd(j,e)))))>>e)&1:
                        visit(m,s,h//p*j,g//(p-1)*(w//p),p0,rem,r,f*j)
                step=p**2 if e%2 else p
                visit(m*step,s//j*((w*step-1)//(p-1)),h,g,p0,rem+((w*step,p),),r,f)
                return
        assert r and dd>0
        if r==2:maxhi=max(maxhi,hi)
        for q in candidates(lo,hi):
            if f%q==0 and e%q:continue
            u=q*q if e%2 else q
            if q<=e and (attainable(gcd(MULT,m*u))>>e)&1:continue
            visit(m*u,s*((q*u-1)//(q-1)),h*q,g*(q-1),q+2,live+((q*u,q),),r-1,f)
    certify.initialize()
    def seed(P,f,m,holes):
        nonlocal seeds
        if not certify.original_restrict(P,f,m,holes)>>e&1:return 0
        if attainable(gcd(MULT,m))>>e&1:return 0
        seeds+=1
        n=s=h=g=1
        live=()
        for p,z,active in P:
            if active and e%2 and isqrt(z)**2!=z:z*=p
            j=(p*z-1)//(p-1)
            n*=z
            s*=j
            if active:
                h*=p
                g*=p-1
                live+=((z*p,p),)
            else:
                h*=j
                g*=z
        visit(n,s,h,g,P[-1][0]+2,live,7-len(P),f)
        return 0
    certify.six.restrict=seed
    certify.six.verify(7)
    print('checked',e,seeds,counts,maxhi,flush=True)

if __name__=='__main__':
    for e in map(int,sys.argv[1:]):check(e)
