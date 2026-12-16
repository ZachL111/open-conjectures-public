"""Independent small case check via the alternating q-Dixon sum in
Warnaar and Zudilin, arXiv:2502.03993v2, page 5.
"""
from functools import lru_cache
from explore import profile


@lru_cache(None)
def G(m,k):
    if k==0 or k==m:return (1,)
    p=[0]*(k*(m-k)+1)
    for i,c in enumerate(G(m-1,k-1)):p[i]+=c
    for i,c in enumerate(G(m-1,k)):p[i+k]+=c
    return tuple(p)


def dixon(l,m,n):
    d=l*l+m*m+n*n
    a=[0]*(d+1)
    for t in range(-n,n+1):
        p=[(-1 if t%2 else 1)]
        for r in (l,m,n):
            g=G(2*r,r+t)
            v=[0]*(len(g)+len(p)-1)
            for i,x in enumerate(p):
                for j,y in enumerate(g):v[i+j]+=x*y
            p=v
        for i,v in enumerate(p):a[i+t*(3*t-1)//2]+=v
    return a


def check(l,m,n):
    a=dixon(l,m,n)
    b=[1]+[0]*(len(a)-1)
    for j,k in enumerate(profile(l,m,n),1):
        for _ in range(abs(k)):
            if k>0:
                for i in range(j,len(a)):b[i]+=b[i-j]
            else:
                for i in range(len(a)-1,j-1,-1):b[i]-=b[i-j]
    assert a==b==a[::-1]
    for i in range(1,(len(a)+1)//2):
        assert a[i]>=a[i-1]
        if n>0:
            tie=(l,m,n,i)==(3,1,1,5)
        elif m>0:
            tie=(l,m,i)==(3,1,5)
        else:
            tie=i==1 or (l,i) in {(3,4),(4,5),(4,7),(6,17)}
        assert (a[i]==a[i-1])==tie,(l,m,n,i)


if __name__=='__main__':
    if not __debug__:raise RuntimeError("Enable assertions")
    count=0
    for l in range(10):
        for m in range(l+1):
            for n in range(m+1):
                check(l,m,n)
                count+=1
    print("Direct q-Dixon checks passed",count)
