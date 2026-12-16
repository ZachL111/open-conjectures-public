"""Quasi-polynomial interpolation for differences k=2,3,4."""
from math import comb,lcm
from functools import lru_cache
from fixed import components

if not __debug__:raise RuntimeError('Use assertions')


@lru_cache(None)
def row(k,n,parity=False):
    d=k*(3*n+k)
    t=(d+parity)//2
    p=[1]+[0]*t
    for j in range(1,k+1):
        for b,s in ((2*n+2*j-1,-1),(n+j,1)):
            for i in range(t,b-1,-1):p[i]+=s*p[i-b]
        if j>1:
            for i in range(j,t+1):p[i]+=p[i-j]
    if parity:
        for i in range(t,0,-1):p[i]+=p[i-1]
    return p


def delta(order,f):
    return sum((-1)**(order-i)*comb(order,i)*f(i) for i in range(order+1))


def test(k,parity=False):
    step=lcm(*range(1,k+1))
    d=k-2
    D,N=components(k)
    # The possible numerator degrees are below 3k(k+1)/2.
    T=max(16,k*k,max(len(p)-len(D)+1 for p in N)+parity)
    count=0
    for s in range(1,(3*k+1)//2):
        a=1 if 2*(s+1)<=3*k else 2
        for x in range(T+step):
            for y in range(T+step):
                if x<T and y<T and a*x+y<T:continue
                if k==2 and not parity and (a*x+y)%2:continue
                def f(i,j):
                    r=x+i*step*(x>=T)
                    n=a*r+y+j*step*(y>=T)
                    return row(k,n,parity)[s*n+r]
                for u in range(d+1):
                    for v in range(d-u+1):
                        a0=delta(u,lambda i:delta(v,lambda j:f(i,j)))
                        assert a0>=0,(k,s,x,y,u,v,a0)
                count+=1
    for n in range(T,T+2*step):
        if k==2 and not parity and n%2:continue
        for r in range((3*k*n)%2,k*k+1,2):
            def f(i):
                N=n+2*step*i
                return row(k,N,parity)[(3*k*N+r)//2]
            for j in range(d+1):
                a0=delta(j,f)
                assert a0>=0,(k,n,r,j,a0)
            count+=1
    for n in range(T):
        p=row(k,n)
        if k==2:
            assert (min(p)<0)==bool(n%2)
            assert min(row(k,n,True))>=0
        else:
            assert (min(p)<0)==(n==1)
            assert min(row(k,n,True))>=0
    if k==2:
        for n in range(T,T+2*step):
            assert row(k,n)[-1]==1-2*(n%2)
    print(k,parity,step,T,count)


if __name__=='__main__':
    test(2,True)
    for k in range(2,5):test(k)
    exceptions={(5,3),(6,1),(7,1)}
    for k in range(5,50):
        for n in range(57):
            p=row(k,n)
            assert (min(p)<0)==((k,n) in exceptions)
            if (k,n) in exceptions:assert min(row(k,n,True))>=0
    for k,n,index,value in [(5,3,35,-1),(6,1,27,-5),(7,1,35,-6)]:
        assert [(i,c) for i,c in enumerate(row(k,n)) if c<0]==[(index,value)]
    print('checked',45*57,'small pairs')
