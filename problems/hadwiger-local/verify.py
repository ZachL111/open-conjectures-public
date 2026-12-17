"""Exact scalar checks and five-coordinate examples. Python 3.10 or later."""
from fractions import Fraction as F
from itertools import combinations, permutations
from math import factorial

def scalar():
    assert sum(F(1, factorial(k)) for k in range(5)) > F(8, 3)
    assert sum(F(7,10)**k/factorial(k) for k in range(4)) > 2
    assert F(6,5)*F(30,28) < F(4,3)
    assert F(5,8)*F(10,3)-1 > F(3,2)*F(7,10)
    for m0, c, goal in [(1, F(31), 104), (27, F(19,64), 1)]:
        for b in range(m0,max(m0,5)+1):
            left = F(3,2)*c*F(4,3)**b
            right = (28+2*(b-1).bit_length())*b+14
            print('b',b,'mass',left,'required',right)
            assert left>=right
        ratio = F(10,3)*c + F(1,2**m0)
        assert ratio < goal
        print('ratio <=', ratio)
    assert F(31,2**46) < F(1,8)
    for b in range(1,80):
        for t in range(2,200):
            assert 1+(t*(t+1)//2-1)*(b+1)+(t-1)*b <= 2*b*t*t

def test():
    n=5
    V=tuple(range(n))
    orders=list(permutations(V))
    subsets=[frozenset(s) for k in range(1,n+1) for s in combinations(V,k)]
    def greedy(f,p):
        prefix=frozenset()
        x=[0]*n
        for i in p:
            x[i]=f[prefix|{i}]-f[prefix]
            prefix=prefix|{i}
        return tuple(x)
    def records(f,x):
        full={i:f[frozenset({i})] for i in V}
        tight=[s for s in subsets if f[s]==sum(x[i] for i in s)]
        D=[next(s for s in tight if i in s) for i in V]
        U,W,P=set(V),[],set()
        v=full.copy()
        hist=[]
        checkpoints=[]
        for t in range(2,n+1):
            while True:
                bad=next((s for s in subsets if len(s)<=t and not s.intersection(W)
                          and f[s]<sum(v[j] for j in s)),None)
                if not bad:break
                j=min(j for j in bad&U if full[j]!=x[j])
                hist.append((t,0,sorted(bad).index(j)+1))
                U.remove(j);W.append(j)
            for i in V:
                if len(D[i])!=t:continue
                assert i in W
                while True:
                    candidates=[s for s in subsets if len(s)<=t and s.intersection(W)=={i}]
                    def residual(s):return f[s]-sum(v[j] for j in s-{i})
                    A=min(candidates,key=residual)
                    if A==D[i]:
                        assert residual(A)==x[i]
                        hist.append((t,W.index(i)+1,0))
                        W.remove(i);P.add(i);v[i]=residual(A)
                        break
                    j=min(j for j in A&U if full[j]!=x[j])
                    hist.append((t,W.index(i)+1,sorted(A).index(j)+1))
                    U.remove(j);W.append(j)
            assert set(P)=={i for i in V if 1<len(D[i])<=t}
            assert all(f[s]==sum(full[i] for i in s) for s in subsets if len(s)<=t and s<=U)
            checkpoints.append((tuple(hist),tuple((j,v[j],D[j]) for j in sorted(P))))
        assert not W and len(hist)==2*len(P)
        checks=0
        for cut in range(2,n+1):
            weights=[1]*len(orders)
            for i in sorted(P,key=lambda j:(len(D[j]),j)):
                t=len(D[i])
                allow=bool(x[i] and t<=cut)
                den=2 if allow else 1
                old=sum(weights)
                for l,p in enumerate(orders):
                    first=next(j for j in p if j in D[i])
                    weights[l]*=den-int(first==i)
                assert sum(weights)*t>=old*(den*t-1)
                checks+=1
        return tuple(hist),checkpoints,checks
    cases=[
        [((2,3,4,5,6),7)],
        [((2,2,2,2,2),5),((2,1,0,0,0),1)],
        [((1,1,1,1,1),2),((2,0,0,1,0),2),((1,1,2,3,1),4)],
        [((3,2,5,4,4),9),((3,1,1,4,2),5),((4,1,5,0,0),6)],
        [((2,3,2,3,2),4),((5,5,1,1,1),6),((1,1,5,5,1),6)]]
    total=checks=blockers=0
    for layers in cases:
        f={s:sum(min(cap,sum(w[i] for i in s)) for w,cap in layers)
           for s in [frozenset()]+subsets}
        assert all(f[frozenset({i,j})]>f[frozenset({i})] for i,j in permutations(V,2))
        seen={}
        for x in sorted(set(greedy(f,p) for p in orders)):
            hist,points,num=records(f,x)
            total+=1
            checks+=num
            blockers+=sum(bool(i and j) for t,i,j in hist)
            for h,data in points:
                assert seen.setdefault(h,data)==data
    assert blockers>0
    print('unsigned vectors',total,'conditional tests',checks,'blocker removals',blockers)
from itertools import product
def works(v,p,g,h,unbounded):
    P={i for i in range(3) if p[i]}
    Z=set(range(3))-P
    if any(v[i]*p[i]<=0 for i in P):return False
    if unbounded and g==4:
        return all(abs(v[i])==100 for i in P) and all(abs(v[i])==1 for i in Z)
    for bits in product(range(2),repeat=3):
        A={i for i,b in enumerate(bits) if b}
        c=len(P&A)
        for z in range(g+1):
            r=z+len(Z&A)
            if not r or (z and not c):continue
            y=max(0,2-c)
            if y>h-g:continue
            if r>=g+len(Z)-1:
                if c<len(P):continue
                y=h-g
            delta=sum(abs(v[i]) for i in A&P)-sum(abs(v[i]) for i in A&Z)
            if 10*(y-z)+delta<=0:return False
            if unbounded and delta<=-50:return False
    return True

def check_tables():
    tables={}
    for row in DATA.splitlines():
        if not row.strip():continue
        a,*words=row.split()
        tables[int(a)]=[[tuple(WEIGHTS[c] for c in block[i:i+3])
                         for i in range(0,len(block),3)] for block in words]
    for h in range(2,12):
        long=h>=8
        T=tables[h]
        def reverse(row):return {tuple(-x for x in v) for v in row}
        assert all(len(R)<=8 for R in T)
        assert len(T)==(5 if long else h+1)
        if long:
            assert len(T[4])<=7 and set(T[4])<=set(T[0])
            assert all(reverse(T[i])==set(T[(h-i)%4]) for i in range(4))
        else:
            assert len(T[0])<=7
            assert all(reverse(T[i])==set(T[h-i]) for i in range(h+1))
        count=0
        for g in range(5 if long else h+1):
            windows=[]
            if long:
                if g==4:windows=[T[:4]]
                else:
                    windows=[[T[(i+j)%4] for j in range(g+1)] for i in range(4)]
                    windows.append([T[4]]+T[1:g+1])
            else: windows=[T[i:i+g+1] for i in range(h-g+1)]
            for p in product([-1,0,1],repeat=3):
                k=sum(map(bool,p))
                if g+3-k<2 or h-g+k<2 or (g and not k):continue
                for W in windows:
                    assert any(works(v,p,g,h,long) for R in W for v in R),(h,g,p,W)
                    count+=1
        print('h',h,'list lengths',list(map(len,T)),'checks',count)

WEIGHTS={'a': 1, 'b': 12, 'c': 15, 'd': 100, 'o': 0, 'A': -1, 'B': -12, 'C': -15, 'D': -100}
DATA="""
2 bBBAac aDaAdAdaADAaAADaadooo BbbaAC
3 aAaDadAdD adaaACDaAADdDDA ADAAacdAaadDdda AaAdADaDd
4 ddDbBBDddBbbDDD daDaDddDADdDAcAADDDADDDA aDAAdaDAadaAAADaadooo DAdAdDDdadDdaCaadddaddda DDdBbbdDDbBBddd
5 bbbadDACA ddDaDddAaDddDdDAaCDAaDDD aadddAdAdaDDdDAbBBAdADAd AADDDaDaDAddDdaBbbaDadaD DDdAdDDaAdDDdDdaAcdaAddd BBBADdaca
6 dDaBbbAaD daadaDaDDaACAddDadAdAADA dddddDaAddDddDDbBBDdADAa aCAAcaDaDdAdADdadDddaDDA DDDDDdAaDDdDDddBbbdDadaA DAADAdAddAacaDDdADaDaada DdAbBBaAd
7 dAdDdaCAA adabbbdaDaADAdDADaDDaADD ddAaDddAAAddDaAAaCAAdDAd ddddDAdDDBbbDaDDdDADaDDd DDDDdaDddbBBdAddDdadAddD DDaAdDDaaaDDdAaaAcaaDdaD ADABBBDAdAadaDdadAddAadd DaDdDAcaa
8 dAADaadDDDdddddDDDAACaac ddAddDdDaaDDAdADdDACaDAD dADDadAdDaDdcAaCaAaaDAAd DDaDDdDdAAddaDadDdacAdad aacdAADaaAAC
9 dadcaAaAdaCaDddDdADdDDDd DADCAaAaDAcAdDDdDadDdddD adDdAaaDDAacDAdDDaADADDD ADdDaAAddaACdaDddAadaddd dadcaAaAdaCaDdA
10 daddaDddDdDddDDAddAcAADa dAaDaAddADDaDDDdddAACaac DADDAdDDdDdDDddaDDaCaadA CaacAAAaDaAdaDdAdDdDaDdA daddaDAddAcAADa
11 dadaaDdaAdDDDdADdDDDdACa adAadDdaDaDDAadCaADDaDDD ADaADdDAdAddaADcAaddAddd DADAAdDAaDdddDadDdddDacA dadaaDdaADdAACa
"""
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    scalar()
    test()
    check_tables()
    print('All checks passed.')
