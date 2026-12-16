"""Bounded prefix partition products for tilts below 12."""
def test(k,A,M):
    n=(k*1645*M*M+500)//1000
    def cell(x,y,w,h):
        if w<y:return 0
        p=[1]+[0]*n
        for r in range(1,A+1):
            count=max(0,(k-1)+(r<=x)+(r<=y)+(r<=x+y)-(r<=k*w)-(r<=k*h))
            if r==1:count=k-2
            for _ in range(count):
                for j in range(r,n+1):p[j]+=p[j-r]
        cost=0;ok=True
        for t in range(A+1,n+1):
            cost+=3*p[t-A-1]
            if p[t]<=cost:ok=False;break
        if ok:return 1
        if x==w and y==h:raise ValueError((x,y,t,cost/p[t]))
        if w-x>=h-y:
            mid=(x+w)//2
            return cell(x,y,mid,h)+cell(mid+1,y,w,h)
        mid=(y+h)//2
        return cell(x,y,w,mid)+cell(x,mid+1,w,h)
    print('Low degree bound',k,n,cell(0,0,A,A))


if __name__=='__main__':
    from params import A,M
    for k in A:test(k,A[k],M)
