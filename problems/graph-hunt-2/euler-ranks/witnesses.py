"""Check the arm lengths, orders, diameters and incidences used for the minima."""
from sys import argv


def unicyclic(n,d):
    q=n-d
    t=2*d-n
    def tails(m,u,v,z,i,j):
        assert m+u+v==n and 1<=z<=m//2 and min(u,v)>=1
        assert max(m//2+max(u,v),u+v+z)==d
        assert i==(z==1) and j==[u,v].count(1)
    def fork(m,b,u,v,i,j):
        assert m+b+u+v==n and m>=3 and b>=1 and u>=v>=1
        assert max(u+v,u+b+m//2)==d
        assert i==(b==1) and j==[u,v].count(1)
    if t<=0:
        for z in [1,2]:
            tails(n-4,2,2,z,2-z,0)
        if t==-1:
            tails(n-2,1,1,1,1,2)
    elif q<=3:
        for z in [1,2]:
            tails(q+z,n-q-z-2,2,z,2-z,0)
        tails(q+1,n-q-2,1,1,1,1)
    else:
        for b in [1,2]:
            fork(2*q-4-int(t==1),b,t+2-b+int(t==1),2,2-b,0)
        if t>=2:
            fork(2*q-2,1,t,1,1,1)


def tree(n,d):
    p=n-d-1
    def pair(u,v,w,z,b,i,j):
        assert u>=v>=1 and w>=z>=1 and b>=1 and n==u+v+b+w+z+1
        assert max(u+v,w+z,u+b+w)==d
        assert i==(b==1) and j==[u,v,w,z].count(1)
    def triple(u,v,w,z,y,b1,b2,i,j):
        assert u>=v>=1 and w>=z>=1 and min(y,b1,b2)>=1
        assert n==u+v+w+z+y+b1+b2+1
        assert d==u+b1+b2+w and d>=max(u+v,w+z,u+b1+y,w+b2+y)
        assert i==[b1,b2].count(1) and j==[u,v,w,z,y].count(1)
    if p<2:
        return
    if d>=2*p:
        for b in [1,2]:
            if p<=3:
                pair(2,1,d-b-2,p-1,b,2-b,4-p)
            else:
                pair(d-b-p+2,2,p-2,p-2,b,2-b,0)
        u=1 if p<=3 else d-p
        pair(u,1,d-1-u,p-1,1,1,max(0,4-p)+1)
        return
    if d>=2*p-2:
        for b in [1,2]:
            pair(d-b-p+1,1,p-1,p-1,b,2-b,1)
    for b in [1,2]:
        if d>=p+b:
            pair((d-b)//2,p//2,(d-b+1)//2,(p+1)//2,b,2-b,0)
    if d>=2*p-2:
        return
    for b1,b2 in [(1,1),(1,2),(2,2)]:
        b=b1+b2
        if b==4 and d>p:
            continue
        y=b if d==p else 2
        triple((d-b)//2,(p-y)//2,(d-b+1)//2,(p-y+1)//2,y,b1,b2,4-b,0)
    if d<=p+1:
        triple(d-2-p//2,1,p//2,p//2,(p+1)//2-1,1,1,2,1)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions")
    N=int(argv[1]) if len(argv)>1 else 500
    count=0
    for n in range(17,N+1):
        for d in range(n//2,n):
            tree(n,d)
            count+=1
            if d<=n-2:
                unicyclic(n,d)
                count+=1
    print(f"{count} classes passed at orders 17 to {N}")
