"""Independent checks by threshold creation words, degree partitions and edge sets."""
from itertools import combinations, combinations_with_replacement, product


def create(n):
    for bits in product((0,1),repeat=n-1):
        counts=[0]
        for b in bits:
            if b:
                counts=[d+1 for d in counts]+[len(counts)]
            else:
                counts.append(0)
        yield tuple(sorted(counts,reverse=True))


def pair_formula(d):
    # Using zero-based positions instead of one-based positions.
    n=len(d)
    total=sum(x*x for x in d)
    for i,x in enumerate(d):
        for j in range(i+1,n):
            saving=x+d[j]-i-j
            if saving<=0:
                break
            total-=2*saving
    return total


def diagonals(d):
    upper=[0]*len(d)
    lower=[0]*len(d)
    for i,row in enumerate(d):
        for j in range(row):
            if j>=i:
                upper[j-i]+=1
            else:
                lower[i-j-1]+=1
    return sum((x-y)**2 for x,y in zip(upper,lower))


def predicted(d):
    n=len(d)
    core=[0]*n
    free=[]
    for i,j in combinations(range(n),2):
        if d[i]+d[j]>i+j:
            core[i]+=1
            core[j]+=1
        elif d[i]+d[j]==i+j:
            free.append((i,j))
    for mask in range(1<<len(free)):
        value=core.copy()
        for k,(i,j) in enumerate(free):
            if mask&(1<<k):
                value[i]+=1
                value[j]+=1
        yield tuple(value)


def all_targets(n):
    targets=list(create(n))
    assert len(set(targets))==2**(n-1)
    cases=0
    for rev in combinations_with_replacement(range(n),n):
        d=rev[::-1]
        cases+=1
        empirical={}
        for t in targets:
            v=sum((x-y)**2 for x,y in zip(t,d))
            empirical.setdefault(v,[]).append(t)
        assert min(empirical)==pair_formula(d)==diagonals(d)
        assert set(empirical[min(empirical)])==set(predicted(d))
    return cases


def partitions(total,cap):
    if not total:
        yield ()
    else:
        for x in range(min(total,cap),0,-1):
            for tail in partitions(total-x,x):
                yield (x,)+tail


def candidates(n):
    out={}
    for m in range(1,n-1):
        h,r=divmod(n-2,m)
        if h<2*m+2:
            break
        d=(m+1,)*h+((r+1,) if r else ())
        d=d+(1,)*(n-len(d))
        cost=(m+3)*(n-2)-(4*m**3+15*m*m+17*m)//3-r*(m-r)
        assert cost==pair_formula(d)
        out[d]=cost
    if n==6:
        out[(3,3,1,1,1,1)]=4
    return out


def tree_test(n):
    peak=-1
    hits=set()
    count=0
    lower={}
    for part in partitions(n-2,n-2):
        count+=1
        r=len(part)
        d=tuple(x+1 for x in part)+(1,)*(n-r)
        cost=diagonals(d)
        assert cost==pair_formula(d)
        assert cost>=2*r-4
        lower[r]=min(lower.get(r,cost),cost)
        if cost>peak:
            peak=cost
            hits=set()
        if cost==peak:
            hits.add(d)
    allow=candidates(n)
    assert peak==max(allow.values())
    assert hits=={d for d,x in allow.items() if x==peak}
    for r in range(3,(n+1)//2+1):
        assert lower[r]==2*r-4
    return count,peak,sorted(d[0] for d in hits)


def connected_test(n):
    edges=list(combinations(range(n),2))
    count=0
    for size in range(n-1,len(edges)+1):
        for chosen in combinations(edges,size):
            g=[set() for _ in range(n)]
            for u,v in chosen:
                g[u].add(v)
                g[v].add(u)
            queue=[0]
            seen={0}
            for i in queue:
                for j in g[i]-seen:
                    queue.append(j)
                    seen.add(j)
            if len(queue)!=n:
                continue
            count+=1
            d=tuple(sorted(map(len,g),reverse=True))
            mu=size-n+1
            r=n-d.count(1)
            assert pair_formula(d)>=2*(r-2-mu)
    return count


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for n in range(1,10):
        print("distance",n,all_targets(n),flush=True)
    for n in range(2,7):
        print("connected",n,connected_test(n),flush=True)
    print("n tree_profiles peak_squared maximizing_maximum_degrees")
    for n in range(6,45):
        print(n,*tree_test(n),flush=True)
