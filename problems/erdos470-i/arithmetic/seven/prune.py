"""Exclude all certified excesses outside a small explicit set."""
from functools import lru_cache
from math import gcd
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import certify

@lru_cache(40000)
def attainable(m):
    bits=1
    for j in range(1,109,2):
        if not m%j:
            bits|=bits<<j
    return bits

D=1
for x in range(1,109,2):
    D*=x//gcd(x,D)

def jacobi(a,b):
    assert b>0 and b%2
    a%=b
    s=1
    while a:
        if a%2==0:
            if b%8 in (3,5):
                s=-s
            a//=2
        else:
            if b%4==3 and a%4==3:
                s=-s
            a,b=b%a,a
    return s if b==1 else 0

@lru_cache(100000)
def qr(p,z,e):
    a=0
    while z>1:
        z//=p
        a+=1
    for d in range(3,a+2,2):
        if (a+1)%d:
            continue
        u=(p**d-1)//(p-1)
        g=gcd(e,u)
        while g>1:
            u//=g
            g=gcd(e,u)
        if jacobi(-2*e,u)<0:
            return False
    return True

def search(exempt):
    blocked=sum(1<<e for e in exempt)
    certify.initialize()
    def test(P,f,m,h):
        rem=certify.original_restrict(P,f,m,h & ~blocked & ~attainable(gcd(D,m)))
        candidates=rem
        while candidates:
            b=candidates&-candidates
            candidates-=b
            e=b.bit_length()-1
            g=gcd(D,gcd(f,e))
            if g>1 and attainable(gcd(D,m*(g//gcd(g,m)))) & b:
                rem-=b
            elif e%2 and any(not a and not qr(p,z,e) for p,z,a in P):
                rem-=b
        return rem
    certify.six.restrict=test
    print("exempt",exempt,flush=True)
    certify.six.verify(7)

if __name__=='__main__':
    search((2,6,7,11,14,18,22,26))
