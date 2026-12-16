"""Independent small checks for every admissible partition up to 11."""
from families import admissible,family,partitions


def direct(lam,m,n,kind):
    a,b=family(lam,m,n,kind)
    d=(sum(x*x for x in a)-sum(x*x for x in b))//2
    p=[1]+[0]*d
    for r in b:
        for j in range(1,r+1):
            for t in range(j,d+1):p[t]+=p[t-j]
    for r in a:
        for j in range(1,r+1):
            for t in range(d,j-1,-1):p[t]-=p[t-j]
    assert p==p[::-1] and min(p)>=0
    def inc(q):return all(q[i]>=q[i-1] for i in range(1,(len(q)+1)//2))
    assert inc([x+y for x,y in zip(p+[0],[0]+p)])
    return inc(p)


if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    count=0
    dips=[]
    for k in range(2,12):
        for lam in partitions(k):
            if not admissible(lam):continue
            for kind in 'BC':
                for m in range(1,6):
                    for n in range(1,1+(m//k if kind=='B' else 5)):
                        if not direct(lam,m,n,kind):dips.append((lam,m,n,kind))
                        count+=1
    assert dips==[((1,1),2,1,'B'),((2,1),3,1,'B')]
    print('Direct checks',count,'dips',dips)
