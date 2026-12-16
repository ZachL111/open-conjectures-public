"""Finite diagnostics for the cutoff theorem. The proof does not depend on them."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, gcd, isqrt, prod

if not __debug__:
    raise RuntimeError("enable Python assertions")


def constants():
    assert F(3,16)-F(25,188)>0
    assert F(3*4000-3459,16)-F(25*4000,188)>0
    assert 11**2700 < 10**2700 * 200000**25
    assert F(2700*10,11)>2412
    assert 48*(16*2+2)==1632 and 1632+48*16+1<2410
    for l in range(16,161):
        Y=2**(l-16)
        assert 2*(l+1)*729*Y**2*l**3 < 16**l
        assert 81*2*l**3*400 < 4**l
        assert 200*16**l*9**(l+1)*Y**l < 2**(l**3//16)
        assert comb(24*l,l)>=40**l
        assert 96*40**l > 100*Y*(2+2*16**l)
    print('band parameters',16,160)


def lists():
    count=0
    for d in (4000,4001,4100,7000,15000):
        for scale in (50,55,70,130,1000):
            m=((scale*d+104)//210)*210+105
            a=m-2*d-4
            s=0
            for i in range(d):
                while gcd(a,210)!=1:
                    a+=1
                assert 8*(a-m)>=35*i-16*d-8*214
                assert 10*a<=11*m
                s+=((10**16)*m+a-1)//a
                a+=1
                count+=1
            assert s<=d*10**16
    print('list entries',count)


def products(values):
    a=[1]
    for v in values:
        a += [x*v for x in a]
    return a


def comparison():
    count=checks=ties=0
    for formal in ([6,8,9,12],[4,5,6,7,10],[5,7,11,13,15,17],
                   [5,7,11,13,15,17,21],[9,10,12,15],[5,7,9,11,13]):
        left=products(formal)
        ties+=len(left)-len(set(left))
        old=[x for x in formal if x in (5,7,11,13,17)]
        extra=[p for p in (13,17,19,23,29,31,37,41,43,47,53,59,61,67)
               if p>max(formal)]
        for k in range(len(old)+1):
            for keep in combinations(old,k):
                need=sum(F(1,x) for x in formal if x not in keep)
                new=list(keep)
                for q in extra:
                    if need<=0:
                        break
                    need-=F(1,q)
                    new.append(q)
                if need>0 or len(new)>14:
                    continue
                right=products(new)
                assert len(set(right))==len(right)
                assert prod(new)>=prod(formal)
                # Test tails just before each discontinuity.
                count+=1
                total=0
                l,r=Counter(left),Counter(right)
                for x in sorted(set(left+right),reverse=True):
                    if x<=1:
                        break
                    total+=F(r[x]-l[x],x)
                    assert total>=0
                    checks+=1
    print('comparisons',count,checks,'repeated products',ties)


def crt():
    checked=0
    for primes in ((3,5),(5,7,11),(7,11,13,17),(11,13,17,19,23)):
        Q=prod(primes)
        for size in range(2,min(7,min(primes))):
            ways=Counter(sum(a*(Q//p) for a,p in zip(v,primes)) % Q
                         for v in product(range(size), repeat=len(primes)))
            assert max(ways.values())==1
            assert sum(c*c for c in ways.values())==size**len(primes)
            checked+=len(ways)
    print('CRT digit vectors',checked)


def iteration():
    m,d=315,3
    bits=1
    for j in range(1,m):
        if not m%j:
            bits |= bits<<j
    assert [x for x in range(m-2*d+1) if not (bits>>x)&1]==[2,m-2*d-2]
    bases=[]
    for i in range(16):
        x=F(m-d,d)
        q=int(2*x)+1
        while any(q%a==0 for a in range(2,isqrt(q)+1)):
            q+=1
        assert 2*x<q<F(12,5)*x and q<=m-2*d-5 and gcd(q,m)==1
        bases.append(q)
        m,d=m*q,d*q-(m-d)
        assert F(m-d,d)==x*(q+1)/(q-x)
    print('cutoff-preserving primes',bases)


if __name__=='__main__':
    constants()
    lists()
    comparison()
    crt()
    iteration()
