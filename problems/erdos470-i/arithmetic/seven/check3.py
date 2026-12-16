"""Repeat the calculation away from 3 with the alternative interval routine."""
from pathlib import Path
from math import prod
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import audit

base=audit.candidates
audit.candidates=lambda lo,hi:base(max(5,lo),hi)

def check(P,active,n,sigma,r):
    if len(P)<3 or 2*sigma<=3*n:
        return None
    runs=audit.union(audit.proper(P))
    if not runs or len(runs)%2==0:
        return None
    a,b=runs[len(runs)//2]
    assert a+b==sigma-n
    t=b-a+1
    if 2*t<n or a>10000:
        return None
    G=audit.width(runs)
    for j in range(1,r+1):
        k=len(P)+r-j
        if k<=6:
            primes=(5,7,11,13,17,19)[:k]
            m=prod(primes)
            u=prod(p-1 for p in primes)
            d=m*(2*u-m)//u
        else:
            assert k in (7,8)
            d=101
        if d*t<2*j*n*G:
            return None
    for p,v in active:
        ds=audit.proper([row for row in P if row[0]!=p])
        A=n//v
        if 3*sum(ds)<A:
            return None
        merged=audit.union(ds)
        if not merged or p*v*audit.width(merged)>t:
            return None
    return tuple(y for (_,h),(l,_) in zip(runs,runs[1:])
                 if h<a for y in range(h+1,l))

if __name__=='__main__':
    audit.certify=check
    for k in (7,8):
        assert not audit.run(k,100)
    for k in (7,8,9):
        audit.run(k,0)
