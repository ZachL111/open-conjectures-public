#!/usr/bin/env python3
"""Exact exponent boxes and interval certificates for odd weird squares."""
from bisect import bisect_left, bisect_right
from collections import Counter
from functools import lru_cache
from math import gcd, isqrt, lcm, prod

if not __debug__:
    raise RuntimeError("The checks require assertions.")

LIMIT = 5_000_000
sieve = bytearray(b'\1') * (LIMIT+1)
for i in range(2, isqrt(LIMIT)+1):
    if sieve[i]:
        sieve[i*i::i] = bytes((LIMIT-i*i)//i+1)
primes = [p for p in range(3, LIMIT+1, 2) if sieve[p]]
trial = primes[:160]
wheel = prod(trial[:20])
period = lcm(*range(1,69,2))

def choices(lo,hi):
    lo = max(3,lo)
    if lo > hi:
        return ()
    if hi <= LIMIT:
        return primes[bisect_left(primes,lo):bisect_right(primes,hi)]
    # Includes every prime. Composite additions can only enlarge the tree.
    if hi-lo>=100_000 or lo<=trial[19]:
        assert hi<=LIMIT**2
        return segment(lo,hi)
    return (p for p in range(lo|1,hi+1,2) if gcd(p,wheel)==1)

def segment(lo,hi):
    for start in range(lo|1,hi+1,200000):
        end = min(start+199998,hi)
        mark = bytearray([1])*((end-start)//2+1)
        for p in primes:
            if p*p>end:
                break
            v = max(p*p,((start+p-1)//p)*p)
            if v%2==0:
                v += p
            if v<=end:
                mark[(v-start)//2::p] = bytes(1+(end-v)//(2*p))
        for i,flag in enumerate(mark):
            if flag:
                yield start+2*i

def jacobi(a,n):
    assert n>0 and n%2
    sign = 1
    a %= n
    while a:
        if a%2==0:
            if n%8 in (3,5):
                sign = -sign
            a //= 2
        else:
            if a%4 == n%4 == 3:
                sign = -sign
            a,n = n%a,a
    return sign if n==1 else 0

@lru_cache(100000)
def paid(m,target):
    bits = 1
    for t in range(1,target+1,2):
        if m%t==0:
            bits |= bits<<t
    return bool((bits>>target)&1)

def arithmetic(k,offset,second,third,first=3):
    """Enumerate n on exactly k bases, starting at first, with odd signed excess."""
    assert k>=3 and 0<abs(offset)<=69 and offset%2
    bad = prod(l for l in trial if jacobi(-2*offset,l)<0)

    @lru_cache(120000)
    def good(j):
        if gcd(j,bad)>1:
            return False
        g = gcd(j,offset)
        while g>1:
            j //= g
            g = gcd(j,offset)
        return jacobi(-2*offset,j)==1

    counts = [0]*(k+1)
    def visit(m,s,h,g,r,f,live,pl):
        counts[r] += 1
        d,dd = 2*m-s,2*g-h
        if r==0 and d==-offset:
            assert offset>0 and paid(gcd(period,m),offset), (k,offset,m)
            return
        if d<=0:
            return
        # Signed lower bound H(n) >= 2 - K/n, n >= m*q^2.
        K = max(0,-offset)
        if r==0:
            if dd*m > K*g or not live:
                return
        elif dd>0:
            hi = (2*g*r + K*g//(m*pl))//dd
            lo = max(pl, s//d+1)
            if lo>hi:
                return

        if live:
            w,p = min(live)
            if not r or dd<=0 or (r==1 and hi-lo>3) or (r>1 and w*d<14*m):
                j = (w-1)//(p-1)
                rest = tuple(pair for pair in live if pair[1]!=p)
                if offset%gcd(m,f*j)==0 and good(j):
                    visit(m,s,h//p*j,g//(p-1)*(w//p),r,f*j,rest,pl)
                step = p*p
                visit(m*step,s//j*((w*step-1)//(p-1)),h,g,r,f,
                      rest+((w*step,p),),pl)
                return
        assert r>0 and dd>0
        for q in choices(lo,hi):
            if f%q==0 and offset%q:
                continue
            u = q*q
            if r==1 and s+q*(s-q*d)>max(0,offset):
                continue
            if q<=offset and paid(gcd(period,m*u),offset):
                continue
            nextmin = max(q+2,third) if r==k-1 else q+2
            visit(m*u,s*(u+q+1),h*q,g*(q-1),r-1,f,live+((q*u,q),),nextmin)
    visit(first**2,first**2+first+1,first,first-1,k-1,1,((first**3,first),),second)
    print('search',k,offset,first,second,third,'nodes',sum(counts),'by remaining',*counts,flush=True)
    good.cache_clear()

def proper(slots):
    ds = [1]
    for p,z,active in slots:
        prev = ds.copy()
        v = 1
        while v<z:
            v *= p
            ds.extend(v*d for d in prev)
        assert v==z
    return sorted(ds)[:-1]

def gap(ds):
    total = upper = 0
    for d in ds:
        upper = max(upper,d-total)
        total += d
    return upper

def window(ds):
    # Use a bit vector for the first weights. Before moving
    # beyond 250000, try the exact interval extension at every feasible cut.
    total,bits = 0,1
    for i,d in enumerate(ds):
        total += d
        if total>250000:
            break
        bits |= bits << d
        if i<6 or not (bits>>(total//2))&1:
            continue
        b = max(1,((~bits)&((1<<(total//2))-1)).bit_length())
        if b>68:
            continue
        length = total-2*b+1
        if length<=0:
            continue
        for w in ds[i+1:]:
            if w>length:
                break
            length += w
        else:
            return b, {x for x in range(1,b) if not (bits>>x)&1}
    return None

def certificate(slots,m,s):
    if len(slots)<3 or 4*s<7*m:
        return None
    ds = proper(slots)
    assert sum(ds)==s-m
    info = window(ds)
    if info is None:
        return None
    b,holes = info
    t,G = s-m-2*b+1,gap(ds)
    if 4*t<3*m:
        return None
    for i,(p,z,active) in enumerate(slots):
        if active:
            sub = proper(slots[:i]+slots[i+1:])
            if p*z*gap(sub)>t or (5 if p==3 else 3)*sum(sub)<m//z:
                return None
    second = slots[1][0]
    thresholds = {3:43,4:31,5:71,6:(11 if second==5 else 15 if second==7 else 27)}
    if slots[0][0]==5:
        thresholds = {k:1000 for k in (3,4,5,6)}
    for k in range(len(slots),7):
        if thresholds[k]*t<2*(8-k)*m*G:
            return None
    return b,G,holes

def inventory(first=3):
    count = Counter()
    fringe = {5:set(),7:set(),11:set()}
    def visit(slots,m,s,h,g):
        count['visits'] += 1
        r = 8-len(slots)
        d,dd = 2*m-s,2*g-h
        pl = slots[-1][0]+2
        if dd*pl >= 2*g*r:
            count['low'] += 1
            return
        if d<=0:
            # A subset of already present proper divisors pays this lower
            # endpoint. Every multiple then has a representation.
            target = -d
            assert target<=1000000
            bits = 1
            for x in proper(slots):
                if x>target:
                    break
                bits |= bits<<x
            assert (bits>>target)&1
            count['represented'] += 1
            return
        info = certificate(slots,m,s)
        if info:
            b,G,holes = info
            group = min(11,slots[1][0])
            assert (5 if first==5 else 3)<=len(slots)<=5
            assert G<=(4 if first==5 else {5:2,7:3,11:5}[group])

            if group==5 and slots[2][0] in (17,19):
                assert holes<={2,7,11}
            fringe[group].update(x for x in holes if x%2)
            count[(group,len(slots))] += 1
            count['maxB'] = max(count['maxB'],b)
            return
        assert r>0
        live = [(p*z,p,i) for i,(p,z,active) in enumerate(slots) if active]
        if live and (dd<=0 or min(live)[0]*d<14*m):
            w,p,i = min(live)
            j,z = (w-1)//(p-1),w//p
            visit(slots[:i]+((p,z,False),)+slots[i+1:],m,s,h//p*j,g//(p-1)*z)
            v = p*p
            visit(slots[:i]+((p,z*v,True),)+slots[i+1:],
                  m*v,s//j*((w*v-1)//(p-1)),h,g)
            return
        assert dd>0
        hi = (2*g*r-1)//dd
        assert hi<=LIMIT
        for q in choices(pl,hi):
            v = q*q
            visit(slots+((q,v,True),),m*v,s*(v+q+1),h*q,g*(q-1))
    visit(((first,first**2,True),),first**2,first**2+first+1,first,first-1)

    print('inventory',first,count['visits'],'low',count['low'],'represented',
          count['represented'],'maxB',count['maxB'])
    for group in fringe:
        if not fringe[group]:
            continue
        print('group',group,'counts at 3 through 6',*(count[group,k] for k in range(3,7)),
              'odd holes',*sorted(fringe[group]),flush=True)
    return fringe

def checks():
    fringe = inventory()
    other = inventory(5)
    assert not other[5] and not other[11]
    # Positive deficiency at complete square prefixes.
    for k,second,third,start,stop in (
            (3,5,7,1,41),(4,5,7,1,29),(5,5,7,1,69),(6,5,7,1,9),
            (6,7,11,11,13),(6,11,13,15,25),(7,7,11,1,5),(7,11,13,7,9)):
        for d in range(start,stop+1,2):
            arithmetic(k,-d,second,third)
    for d in (1,3,5,7):
        arithmetic(7,-d,7,9,5)
    for k in (7,8):
        for e in sorted(other[7]):
            arithmetic(k,e,7,9,5)
    # Every positive hole is tested except the stated surviving cases.
    for group in (5,7,11):
        for k in range(3,9):
            for e in sorted(fringe[group]):
                if group==5 and k>=7 and e in (7,11):
                    continue
                if group==7 and k==8 and e in (5,15):
                    continue
                arithmetic(k,e,group,group+2)
    arithmetic(7,-1,5,23)
    print('complete')

if __name__=='__main__':
    checks()
