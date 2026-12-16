"""Direct signed-product expansion of Askey's G2 q-factorial ratio.

Input formula as in Warnaar-Zudilin, q-rious and q-riouser, p. 3.
"""
from collections import Counter


def lengths(m,n):
    return (2*m,2*n,3*n,3*(m+n)), (m,n,n,m+n,m+2*n,2*m+3*n)


def degree(m,n):
    a,b=lengths(m,n)
    return (sum(x*x for x in a)-sum(x*x for x in b))//2


def polynomial(m,n):
    a,b=lengths(m,n)
    c=Counter(j for x in b for j in range(1,x+1))
    c.subtract(j for x in a for j in range(1,x+1))
    d=degree(m,n)
    p=[1]+[0]*d
    for r,t in sorted(c.items()):
        if t>=0:
            for _ in range(t):
                for j in range(r,d+1):
                    p[j]+=p[j-r]
        else:
            for _ in range(-t):
                for j in range(d,r-1,-1):
                    p[j]-=p[j-r]
    assert p==p[::-1] and min(p)>0
    return p


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions")
    actual=[]
    count=0
    for s in range(1,36):
        for n in range(s+1):
            m=s-n
            p=polynomial(m,n)
            events=[(j,p[j]-p[j-1]) for j in range(1,(len(p)+1)//2) if p[j]<=p[j-1]]
            count+=1
            assert degree(m,n)==3*(m*m+n*n)
            actual.extend((m,n,i,z) for i,z in events)
    assert actual==[(1,1,2,0),(1,1,3,0),(3,1,15,0)]
    print("Checked",count,"direct products. Nonpositive lower differences",actual)
