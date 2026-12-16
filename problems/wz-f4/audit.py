"""Small independent full-degree products, using the same input forms."""
from explore import endpoints
if not __debug__:raise RuntimeError('Assertions required')

def direct(m,n):
    a,b=endpoints(m,n)
    d=(sum(j*j for j in a)-sum(j*j for j in b))//2
    p=[1]+[0]*d
    for r in b:
        for j in range(1,r+1):
            for t in range(j,d+1):p[t]+=p[t-j]
    for r in a:
        for j in range(1,r+1):
            for t in range(d,j-1,-1):p[t]-=p[t-j]
    assert p==p[::-1] and min(p)>=0
    return [t for t in range(1,d//2+1) if p[t]<=p[t-1]]


if __name__=='__main__':
    tested=0
    for k in range(1,13):
        for m in range(k+1):
            assert not direct(m,k-m)
            tested+=1
    print('Strict independent products',tested)
