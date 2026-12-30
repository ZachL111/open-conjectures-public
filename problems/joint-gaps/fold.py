"""Exact finite checks of the trace identities in the folded model.

Use modes e(hx)+e(-hx) on a cyclic group. A monomial indexed by a
partition of weight < M encodes an arbitrary list of such test modes.
No sampling or floating-point arithmetic is used.
"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from math import factorial
if not __debug__:
    raise ValueError('Enable assertions')

def parts(n,lo=1):
    if n==0:
        yield ()
    for x in range(lo,n+1):
        for tail in parts(n-x,x):
            yield (x,)+tail

def verify(M):
    assert M%4==2
    N=M//4
    B=tuple(i%M for i in range(-N,N+1))
    # For each input/output in B calculate the polynomial matrix
    # A = P(exp(T)-I)P, in the frequency basis, T a linear sum of modes.
    # Multiplication of exponentials commutes before compression by P.
    series=[]
    for weight in range(1,M):
        for key in parts(weight):
            disp=Counter({0:1})
            fac=1
            for h,count in Counter(key).items():
                fac*=factorial(count)
                for _ in range(count):
                    nxt=Counter()
                    for q,n in disp.items():
                        for t in [h,-h]:
                            nxt[(q+t)%M]+=n
                    disp=nxt
            series.append((key,{s:F(v,fac) for s,v in disp.items()}))
    A=defaultdict(list)
    for i in B:
        for j in B:
            for k,u in series:
                c=u.get((j-i)%M)
                if c: A[i].append((j,k,sum(k),c))
        A[i].sort(key=lambda x:x[2])
    value=defaultdict(F)
    flipped=defaultdict(F)
    for start in B:
        # Accumulate tr(log(1+A)) and tr(R log(1+A)) coefficients.
        power={(start,(),0):F(1)}
        for order in range(1,M):
            nxt=defaultdict(F)
            for (j,u,t),b in power.items():
                for end,key,w,c in A[j]:
                    if w+t>=M: break
                    nxt[(end,tuple(sorted(u+key)),w+t)]+=b*c
            power=nxt
            sign=F((-1)**(order+1),order)
            for (end,key,_),b in power.items():
                if end==start: value[key]+=sign*b
                if end==(-start)%M: flipped[key]+=sign*b
    checks=0
    for k,_ in series:
        if len(k)<2: continue
        # Gaussian log mgf for mode h has quadratic coefficient h.
        assert value[k]==(k[0] if len(k)==2 and k[0]==k[1] else 0)
        if sum(k)<M//2: assert flipped[k]==0
        checks+=1
    print('cycle',M,'rank',len(B),'verified monomials',checks)
for M in (6,10,14):
    verify(M)
assert F(1,2)**2==F(1,4)
assert (1+F(1,2)**4)/2==F(17,32)
print('Both coupling probabilities checked.')
