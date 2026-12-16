"""Low coefficients for Warnaar-Zudilin B and C partition families."""
from fractions import Fraction as F
from pathlib import Path
import sys
from families import parts
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'super-narayana'/'unimodality'))
from bounds import exp_bounds
if not __debug__:raise RuntimeError("Enable assertions")
M=22
I=F(1645*M*M,1000)


def cutoff(lam,kind):
    K=sum(lam)+1
    return max((499//K)+1,80 if kind=='D' else 0)


def test(cover,first,mu):
    cover.remove(1)
    end=int(mu+F(1,2))
    if end<=first:return True
    p=[1]+[0]*end
    for j in cover:
        for r in range(j,end+1):p[r]+=p[r-j]
    cost=0
    for t in range(first+1,end+1):
        cost+=p[t-first-1]
        if p[t]<cost:return False
    return True


def dense(lam,kind):
    L=cutoff(lam,kind)
    cover=[]
    for t in lam[1:]:cover.extend(range(1,t*L+1))
    assert test(cover,lam[0]*L,I*(len(lam)+(kind=='B')))


def sparse(lam):
    L=cutoff(lam,'D')
    k=sum(lam)
    for m in range(1,L//(k+1)+1):
        cover=[]
        for t in lam:cover.extend(range(1,t*m+1))
        cover.extend(range((k+1)*m+1,L+1))
        assert test(cover,k*L,I*len(lam)),(lam,m)
    start=L//(k+1)+1
    last=start
    while True:
        cover=[]
        for t in lam:cover.extend(range(1,min(L,t*last)+1))
        first=max(L,lam[0]*last)
        if test(cover[:],first,I*len(lam)):break
        mu=I+sum(top[t*last] for t in lam)-low[(k+1)*last]
        assert test(cover,first,mu),(lam,last,float(mu))
        last+=1
    print("D",lam,"transition at",last)


if __name__=='__main__':
    low=[F(0)]
    top=[F(0)]
    scale=10**12
    for j in range(1,1001):
        a,b=exp_bounds(F(j,M))
        low.append(low[-1]+F((scale*j*a/(1-a)).__floor__(),scale))
        top.append(top[-1]+F((scale*j*b/(1-b)).__ceil__(),scale))
    for lam in parts:
        dense(lam,'B')
        dense(lam,'C')
        sparse(lam)
    print("Low coefficients passed")
