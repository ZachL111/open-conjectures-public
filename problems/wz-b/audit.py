"""Diagnostic cross-checks for the B-family. No part of the proof depends on them."""
from fixed import polynomials
from small import row


def direct(m,n):
    # Expand (1-q)B from the original five factorials.
    k=m-n
    d=k*k+3*k*n
    a=[1]+[0]*(d+1)
    for r in [2*m,n,1]:
        for j in range(1,r+1):
            for i in range(d+1,j-1,-1):a[i]-=a[i-j]
    for r in [m,k,2*n]:
        for j in range(1,r+1):
            for i in range(j,d+2):a[i]+=a[i-j]
    assert all(x==-y for x,y in zip(a,reversed(a)))
    assert row(k,n)==a[:d//2+1] if k else a==[1,-1]
    exceptions={(4,1),(5,1),(7,1),(8,1),(8,3)}
    assert (min(a[:d//2+1])<0)==((m,n) in exceptions or k==2 and n%2==1)


def bounds(k):
    # Ordinary q-series for each numerator slice; compare the cyclotomic lower bound.
    scale,lower=polynomials(k)
    cutoff=4*k*k
    a=[[0]*(cutoff+1) for _ in lower]
    a[0][0]=1
    for j in range(2,k+1):
        for t in range(j,cutoff+1):a[0][t]+=a[0][t-j]
    for u in (2,1):
        for j in range(1,k+1):
            b=j*u-(u-1)
            for c in range(len(a)-1,u-1,-1):
                for i in range(b,cutoff+1):
                    a[c][i]+=(-1)**(u-1)*a[c-u][i-b]
    for c,p in enumerate(lower):
        for v,h in enumerate(a[c]):
            w=0
            for t in reversed(p):w=w*v+t
            assert scale*h>=w,(k,c,v)
    return (cutoff+1)*len(a)


if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    for m in range(41):
        for n in range(m+1):direct(m,n)
    print('independent factorial expansions',41*42//2)
    print('direct series comparisons',sum(bounds(k) for k in range(5,21)))
