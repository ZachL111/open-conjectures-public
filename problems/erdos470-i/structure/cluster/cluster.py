"""Odd weird multiples of 815634435 with at most four additional primes."""
from math import gcd, isqrt, prod
from collections import Counter
from itertools import combinations
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).parent.parent / 'nine'))
from search import interval_primes, primes_through

M=815634435
A=M//3
R=A-1
L=M-4
U=4*M//3-47
z=Counter()


def bounds():
    assert M==1155*547*1291 and M%12==3
    assert 2304*548*1292==2*M-6
    assert list(interval_primes(M-10,M+26))==[M-4,M+26]
    assert list(interval_primes(U,4*M//3))==[U]
    Q=3*M//2-81
    assert list(interval_primes(Q,3*M//2+5))==[Q]
    assert M*(3*M//2+5+3*L)<3*L*(3*M//2+5)
    W=2*M-40
    assert M*((L+M+26)*W+2*L*(M+26))<3*L*(M+26)*W
    assert 2*M*(L-1)*(M+25)**2-(2*M-6)*L*(M+26)**2>100
    base=(3,5,7,11,547,1291)
    assert prod(base)==M and all(list(interval_primes(p,p))==[p] for p in base)
    assert all(3<=(2*M-6)//(p+1)-6*p<=M-9 for p in base)
    assert M*(M+26+2*L)<3*L*(M+26)


def candidates():
    # x=M+12*i, x+e prime for at least three offsets e.
    n=1+(U+2-M)//12
    offsets=(-2,2,4,8)
    small=primes_through(isqrt(M+12*(n-1)+8))
    rows=[]
    for e in offsets:
        row=bytearray(b'\1')*n
        start=M+e
        assert gcd(start,6)==1
        for w in small[2:]:
            i=(-start*pow(12,-1,w))%w
            row[i:n:w]=b'\0'*(1+(n-1-i)//w)
        rows.append(row)
    for i,(b,c,d,e) in enumerate(zip(*rows)):
        if b+c+d+e<3:continue
        x=M+12*i
        P=tuple(x+y for y,row in zip(offsets,rows) if row[i])
        for p,q,r in combinations(P,3):
            if L<=p<=U:
                yield x,p,q,r


def exclude(x,p,q,r):
    E=M+x
    delta=E//6
    assert E%12==6
    z['clusters']+=1
    if gcd(E,2*M-6)!=6:
        z['old gcd']+=1
        return

    def box(t,v,c,d,free):
        z['calls']+=1
        u=A*t-v
        g=A*d-c
        assert u>0 and g>0
        lo=max(r+1,(v-delta+u-1)//u)
        hi=(A*d-1)//g
        if lo>hi:return
        if hi-lo<=12:
            for w in range(lo|1,hi+1,2):
                # Treat all odd integers as a superset of primes.
                if gcd(w,A*t*d)>1:continue
                a=c-(w-1)*g
                b=v-(w-1)*u
                if a<=0:continue
                m=w
                while m*a<=c:
                    m*=w
                if m*b>v+delta*(w-1):continue
                if not free:
                    assert c==v and d==t and a==b
                    z['fixed']+=1
                    # Need m*b=v+delta*(w-1). Continue if next power can fit.
                    while m*b<=v+delta*(w-1):
                        if m*b==v+delta*(w-1):
                            raise ArithmeticError((x,p,q,r,t,w,m))
                        m*=w
                else:break
            else:return
        assert free
        z['split']+=1
        item=min(free)
        pw,w,m,s=item
        rem=tuple(y for y in free if y!=item)
        if delta%gcd(s,A)==0:
            box(t,v,c//w*s,d//(w-1)*m,rem)
        box(t*w,v//s*(s*w+1),c,d,rem+((pw*w,w,pw,s*w+1),))

    primes=(p,q,r)
    t=p*q*r
    box(t,R*prod(v+1 for v in primes),R*t,prod(v-1 for v in primes),
        tuple((v*v,v,v,v+1) for v in primes))


if __name__=='__main__':
    bounds()
    for x,p,q,r in candidates():exclude(x,p,q,r)
    print(dict(z))
