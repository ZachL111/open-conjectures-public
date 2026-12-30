"""Independent check of the n=15 arithmetic eliminations. Python 3.10+."""
from itertools import product
from math import prod, gcd, lcm
from collections import Counter

def primes(n):
    f={}
    p=2
    while p*p<=n:
        while n%p==0:
            f[p]=f.get(p,0)+1
            n//=p
        p+=1 if p==2 else 2
    if n>1: f[n]=1
    return f

def sizes(S,N,P,F):
    p=max(P)
    mask=prod(a**d for a,d in F.items() if a not in P)
    step=lcm(p-1,mask)
    floor=(450 if len(P)==1 else 396)*p
    for u in range(step,S+1,step):
        if floor*u<2*N*(p-1):continue
        if P=={2} and (u==mask or (S-u)%2):continue
        yield u

def residuals(F,P,b0,w):
    factors=[[(p,e) for e in range(a+1)] for p,a in F.items() if b0%p]
    for choice in product(*factors):
        R={p for p,e in choice if e}
        if not R>P:continue
        T=prod((p-1)*p**(e-1) for p,e in choice if e)
        m=lcm(T,b0)
        if m<=w:yield (R,m)

def test():
    report=Counter()
    fails=[]
    survivors=[]
    for j in range(1,16):
        for s in range(1,min(4*(452-30*j),928 if j>=6 else 10**9)):
            report['initial']+=1
            N=225*s+15*j
            F=primes(N)
            odd=N//2**F.get(2,0)
            if s%2 and s<odd:continue
            report['parity']+=1
            b0=prod(p for p in [3,5] if F[p]==1)
            if s%b0:continue
            report['defect']+=1
            options=[]
            for p in F:
                if b0%p==0:continue
                for P in ([{p},{2,p}] if p>2 and 2 in F else [{p}]):
                    options.extend((P,u) for u in sizes(s,N,P,F))
            if not options:continue
            report['eligible pairs']+=1
            report['eligible quadruples']+=len(options)
            if any(not (A<=B or B<=A) for A,_ in options for B,_ in options):
                fails.append((s,j,N,b0,F,options))
                continue
            for P,u in options:
                w=s-u
                if w:
                    admissible=list(residuals(F,P,b0,w))
                    if not admissible:continue
                    report['nonempty admissible with w>0']+=1
                    if w%gcd(*(c for R,c in admissible)):continue
                    report['gcd pass with w>0']+=1
                    other=prod(q**a for q,a in F.items() if q not in P and all(q not in R for R,c in admissible))
                    if w%other:continue
                    report['omitted-prime pass with w>0']+=1
                else:report['w=0']+=1
                survivors.append((s,j,N,b0,sorted(P),u))
    assert not fails, fails
    assert tuple(report[key] for key in ('initial', 'parity', 'defect',
                'eligible pairs', 'eligible quadruples')) == (12505,6273,891,16,36)
    rows=sorted((s,j,N,prod(P),u,s-u) for s,j,N,b0,P,u in survivors)
    assert len(rows)==7
    for row in rows:
        print('%3d %2d %6d %5d %5d %4d' % row)

if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Run without -O to retain the assertions.')
    test()
