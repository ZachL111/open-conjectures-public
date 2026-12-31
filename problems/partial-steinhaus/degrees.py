"""Check sections, line degrees and tables with exact integer arithmetic."""
from itertools import product
from math import comb
from seven import SEEDS, rotate

def section(p,a,b,c):
    m=p*p
    h=(p-1)//2
    correction=0
    B=b**p
    for r in range(1,h+1):
        B+=comb(p,r)*comb(p-r,r)*(a*c)**r*b**(p-2*r)
        correction+=comb(h,r)*(-4)**r*(a*c)**(r-1)*b**(p-1-2*r)
    half=pow(2,-1,p)
    A=a**p+p*half*b*b*a*correction
    C=c**p+p*half*b*b*c*correction
    B+=p*b*(2*a*c*correction-a**(p-1)-c**(p-1))
    return A%m,B%m,C%m

def check_degree(p):
    vals={x:section(p,*x) for x in product(range(p),repeat=3)}
    assert all(all((a-b)%p==0 for a,b in zip(x,y)) for x,y in vals.items())
    deg=0
    for t in range(p+1):
        for a,b in product(range(p),repeat=2):
            F=[]
            for s in range(p):
                if t<p:
                    x=((a+t*t*s)%p,(b-2*t*s)%p,s)
                    A,B,C=vals[x]
                    F.append((A+t*B+t*t*C)%(p*p))
                else:
                    F.append(vals[(s,b,a)][2])
            assert all((y-F[0])%p==0 for y in F)
            F=[(y-F[0])//p%p for y in F]
            d=0
            while any(y!=F[0] for y in F):
                F=[(y-z)%p for y,z in zip(F[1:],F)]
                d+=1
            deg=max(deg,d)
    assert deg==(p-3)//2
    print(f"Prime {p}. Checked {p*p*(p+1)} lines, maximum degree {deg}.")

def check_five():
    def W(a,b,c,t):
        A,B,C=section(5,a,b,c)
        return (A+5*c+t*B+t*t*(C-5*a))%25
    for a,b,s,t in product(range(5),repeat=4):
        diff=W(a+t*t*s,b-2*t*s,s,t)-W(a,b,0,t)
        assert (diff-5*s*(1-t**4-t*t-2*a*a*(b+t**3*a)**2))%25==0
    print("Checked all 625 finite-direction values of the slope formula at five.")

def check_seven():
    D={(0,0,0):(0,0,0)}
    counts=[]
    for seed in SEEDS:
        before=len(D)
        x=seed
        for j in range(8):
            a,b,c=x
            for e in [1,-1]:
                for k in range(1,7):
                    y=tuple(k**7*q%49 for q in (a,e*b,c))
                    key=tuple(v%7 for v in y)
                    if key in D:assert D[key]==y
                    D[key]=y
            x=rotate(x)
        assert x==tuple(18*i%49 for i in seed)
        counts.append(len(D)-before)
    assert counts==[48,48,24,6,48,48,48,24,48]
    assert len(D)==343
    v=(0,0,1)
    for t in [0,1,4,2,None,5,3,6]:
        a,b,c=v
        if t is None:assert b%7==c%7==0 and a%7
        else:assert c%7 and (a-c*t*t)%7==0 and (b+2*c*t)%7==0
        v=rotate(v)
    table=[[0,4,1,5,2,6,3],[0,5,4,1,6,3,2],[0,3,4,2,1,6,5],
           [6,5,2,3,1,4,0],[3,2,1,5,6,4,0],[6,0,5,3,4,1,2]]
    reps=[(0,0),(0,1),(1,0),(1,1),(1,2),(1,3)]
    for (a,b),row in zip(reps,table):
        assert [(D[(a,b,c)][0]-a)//7 for c in range(7)]==row
    for a,b in product(range(7),repeat=2):
        assert len({(D[(a,b,c)][0]-a)//7 for c in range(7)})==7
    print("Checked all orbit counts, directions and rows in the example at seven.")

if __name__=="__main__":
    for p in [5,7,11,13,17,19,23]:
        check_degree(p)
    check_five()
    check_seven()
