"""Finite tests for the stopping, smooth-factor and product-count steps."""
from itertools import combinations
from math import prod, lcm, gcd
from collections import Counter

def sieve(n):
    b=bytearray([1])*(n+1)
    b[:2]=b'\0\0'
    for i in range(2,int(n**0.5)+1):
        if b[i]:
            b[i*i::i]=bytes(len(range(i*i,n+1,i)))
    return [i for i in range(n+1) if b[i]]

primes=sieve(50000)
def factors(n):
    for p in primes:
        if p*p>n:
            break
        while n%p==0:
            yield p
            n//=p
    if n>1:yield n

X=1000000
C=[]
for n in range(3,X,2):
    F=list(factors(n))
    if len(F)>1 and len(set(F))==len(F) and all((n-1)%(p-1)==0 for p in F):
        C.append((n,F))
assert len(C)==43
print('Carmichael numbers below 1000000:',len(C))
for D in [11,23,47,73,113,137]:
    hist=Counter()
    for n,F in C:
        if n*D**3<=X:continue
        if max(F)>D:
            b=n//max(F)
            assert (b-1)%(max(F)-1)==0
            continue
        a=M=1
        for p in F:
            a*=p
            M=lcm(M,p-1)
            if a*D**3>=X or M>D:break
        assert a*M<=X and gcd(a,M)==1 and n%a==0 and (n-1)%M==0
        hist[a,M]+=1
    assert all(k*a*m<=2*X for (a,m),k in hist.items())
    print('D, undismissed, distinct stopping products:',D,sum(hist.values()),len(hist))
for y in [3,7,17,31,61]:
    groups=Counter()
    for p in primes:
        if p<=25000:continue
        d=prod(q for q in factors(p-1) if q>y)
        assert (p-1)%d==0 and all(q<=y for q in factors((p-1)//d))
        groups[d]+=1
    assert max(groups.values())*len(groups)>=sum(groups.values())
    print('cutoff, largest common-factor class:',y,max(groups.values()))
# Compare convolution of residue counts with direct subset enumeration.
for M in [80,120,180,240,360,840,2520]:
    P=[p for p in primes if M%(p-1)==0 and gcd(p,M)==1][:14]
    vals=Counter({1:1})
    for p in P:
        vals+=Counter({a*p%M:n for a,n in vals.items()})
    direct=Counter()
    for k in range(len(P)+1):
        for f in combinations(P,k):
            n=prod(f)
            direct[n%M]+=1
            if k>=2 and n%M==1:
                assert all((n-1)%(p-1)==0 for p in f)
    assert vals==direct
    print('modulus, primes, subsets with product one:',M,len(P),vals[1])
