"""Find missing small excesses after adjoining two large prime bases."""
from math import prod, gcd
from bisect import bisect_left,bisect_right
from collections import Counter
from functools import lru_cache
from search import primes_through,divisors,subset_bits,pair_checks


primes=primes_through(5000000)

@lru_cache(maxsize=None)
def least(p,delta,B,e):
    # Any exponent in a solution must pass this divisibility test.
    while True:
        m = p**e
        s = (m*p-1)//(p-1)
        if delta % gcd(s,B)==0:
            return e,m,s
        e += 1


def solve(h,k,first):
    A,B = h//3-1,h//3
    hcoins=divisors(h)
    counts=Counter()
    maxdepth=[0,0,0]
    cap=12*h
    allbits=(1<<cap)-1
    candidates=sum(1<<n for n in range(6,cap,12))
    hbits=subset_bits(hcoins)
    N=len(primes)

    def add(mask,p):
        if p<cap:
            for d in hcoins:
                if p*d>=cap:
                    break
                mask |= mask << (p*d)
            mask &= allbits
        return mask

    def test(P,H,t,v,a,b,free,delta):
        # t=product of minimum powers, v=A*sigma(t).
        # a/b is the upper bound for A*sigma(t)/t.
        counts['nodes']+=1
        u=B*t-v
        if -u==delta:
            raise ArithmeticError((h,P,t,v,free,delta))
        if -u>delta or u==0:
            return
        g=B*b-a
        remain=k-len(P)
        if remain==0 and g>=0:
            return

        if (g<=0 and u>0) or u<0 or remain==0:
            if not free:
                return
            split=True
        else:
            split=False
            lo=max(P[-1]+1,(v-delta+u-1)//u)
            hi=(remain*B*b-1)//g
            if lo>hi:
                return
            start=bisect_left(primes,lo)
            if remain==1:
                # For the last prime p and p^j, the lower and upper tests are
                # p^j(v-(p-1)u)<=v+delta(p-1), p^j(a-(p-1)g)>a.
                maxdepth[1]=max(maxdepth[1],hi)
                if hi<=primes[-1]:
                    end=bisect_right(primes,hi)
                    if start==end:
                        return
                    if end-start>2 and free:
                        split=True
                    Q=primes[start:end] if not split else ()
                else:
                    if hi-lo>12 and free:
                        split=True
                    Q=range(lo|1,hi+1,2) if not split else ()
                if not split:
                    for q in Q:
                        c=a-(q-1)*g
                        d=v-(q-1)*u
                        if c<=0:continue
                        powq=q
                        while powq*c<=a:
                            powq*=q
                        if powq*d>v+delta*(q-1):continue
                        if free and (q>primes[-1] or len(Q)>1):
                            split=True
                            break
                        append(P,H,t,v,a,b,free,delta,q)
                    if not split:
                        return
            else:
                maxdepth[2]=max(maxdepth[2],hi)
                if hi>primes[-remain]:
                    if free:split=True
                    else:raise ArithmeticError(('sieve',P,hi))
                if not split:
                    for index in range(start,N-remain+1):
                        q=primes[index]
                        if q>hi:break
                        # Remaining allowance is filled with the smallest legal primes.
                        tail=primes[index:index+remain]
                        if a*prod(tail)<=B*b*prod(p-1 for p in tail):break
                        append(P,H,t,v,a,b,free,delta,q)
                    return
        assert split and free
        counts['splits']+=1
        elem=min(free)
        pe,p,e,s=elem
        rem=tuple(x for x in free if x!=elem)
        assert a%p==0 and b%(p-1)==0 and v%s==0
        m=pe//p
        test(P,H,t,v,(a//p)*s,(b//(p-1))*m,rem,delta)
        exponent,power,sig=least(p,delta,B,e+1)
        maxdepth[0]=max(maxdepth[0],exponent)
        test(P,H,t*(power//m),v//s*sig,a,b,rem+((p*power,p,exponent,sig),),delta)

    def append(P,H,t,v,a,b,free,delta,p):
        bits=add(H,p)
        if (bits>>(6*delta))&1:
            return
        e,r,s=least(p,delta,B,1)
        test(P+(p,),bits,t*r,v*s,a*p,b*(p-1),free+((p*r,p,e,s),),delta)

    for i,p in enumerate(primes):
        if p<first: continue
        if p>k*B:break
        hp=add(hbits,p)
        for j in range(i+1,N):
            q=primes[j]
            tail=[p]+primes[j:j+k-1]
            if A*prod(tail)<=B*prod(r-1 for r in tail):break
            counts['pairs']+=1
            pair_checks(h,p,q)
            mask=add(hp,q)
            missing=candidates&~mask
            if missing: counts['pairs with holes']+=1
            while missing:
                bit=missing & -missing
                delta=(bit.bit_length()-1)//6
                missing^=bit
                e,r,s=least(p,delta,B,1)
                append((p,),hp,r,A*s,A*p,p-1,((p*r,p,e,s),),delta,q)
    print('done',h,k,counts,maxdepth,flush=True)


if __name__ == '__main__':
    solve(315,6,311)
    solve(1155,5,1151)
