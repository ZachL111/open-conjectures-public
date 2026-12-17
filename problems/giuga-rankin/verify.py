"""Exact finite tests for the proof, without floating point or dependencies."""
from math import prod, gcd, lcm, comb, isqrt
from itertools import combinations

def divisors(m):
    return sorted({e for d in range(1,isqrt(m)+1) if m%d==0 for e in (d,m//d)})

def powerset(f):
    for i in range(len(f)+1):
        yield from combinations(f,i)

def reduced(a,h):
    lam=lcm(*(p-1 for p in a))
    return lam//gcd(lam,h)

def blocks(n,k=0):
    # Add a new label to a block or start a new block.
    if n==0:
        yield k
    else:
        for i in range(k):
            yield from blocks(n-1,k)
        yield from blocks(n-1,k+1)

for V in [1,2,7,19]:
    # Derivative recurrence for exp(V*(exp(t)-1)).
    B=[1]
    for n in range(1,10):
        B.append(V*sum(comb(n-1,i)*B[i] for i in range(n)))
        assert B[n]==sum(V**k for k in blocks(n))
    print('V, order-nine partition sum',V,B[-1])
records=0
for F in powerset([2,3,5,7,11,13,17,19,23,29]):
    for h in [1,2,5,18,70]:
        for j in range(1,12):
            m=reduced(F,h)
            r=reduced(F,h*j)
            assert m%r==0 and (j*r)%m==0
            assert all(h*m%(p-1)==0 for p in F)
            assert r==lcm(*(reduced([p],h*j) for p in F))
            records+=1
print('Reduced exponent tests',records)
G=[(2,3,5),(2,3,11,13),(2,3,7,41),(2,3,11,17,59),(2,3,11,23,31,47057)]
for F in G:
    k=len(F)
    n=prod(F)
    assert all(divisors(p)==[1,p] and n%(p*p)==p for p in F)
    g=reduced(F,n-1)
    assert reduced(F,g)==1 or (n-1)%reduced(F,g)==0
    if n<=70000:
        assert sum(pow(i,g*(n-1),n) for i in range(n))%n==n-1
    tests=0
    for i in range(k+1):
        pre=sorted(prod(c) for c in powerset(F[:i]))
        assert all(t<=k*s for s,t in zip(pre,pre[1:]))
        a=prod(F[i:])
        m=reduced(F[i:],g)
        for X in [n,n+1,2*n,11*n,n*n-1]:
            if a*a*m>X:continue
            d=min(a*b for b in pre if (a*b)**2*m>=X)
            assert d*d*m<=k*k*X and d%a==0
            assert gcd(d,m)==1 and n%m==1%m
            # Recover independently by CRT from d and m.
            mod=d*d*m
            residue=0
            for p in F:
                if d%p==0:
                    B=mod//(p*p)
                    residue+=p*B*pow(B,-1,p*p)
            if m>1:
                residue+=d*d*pow(d*d,-1,m)
            assert (residue-1)%mod+1==n
            tests+=1
    print('Giuga input, multiplier, final-segment tests',n,g,tests)
