"""Supplementary checks for the variable-depth schedule and pendant padding."""
from sharp import order, build, check, bfs


def schedule(delta,n):
    b=delta-1
    power, H = 1, 1
    while power < (b-1)*n+1:
        power *= b
        H += 1
    cuts = {i for i in range(1,H) if (H-i).bit_length() != (H-i+1).bit_length()}
    return H,cuts


def choose(delta,n):
    H,cuts = schedule(delta,n)
    lo,hi = 1,n+1
    while lo+1<hi:
        mid = (lo+hi)//2
        if order(delta,cuts,mid)<=n:
            lo = mid
        else:
            hi = mid
    base = order(delta,cuts,lo)
    gap = order(delta,cuts,lo+1)-base
    bound = 2+2*delta*(delta-2)+4+2*delta*(2*delta-5)
    assert 0 <= n-base < gap <= bound
    return H,cuts,lo


def padding(delta,n,full=False):
    H,cuts,t = choose(delta,n)
    adj,_,depths,_,_ = build(delta,cuts,t)
    assert max(depths) <= H
    if full:
        check(delta,cuts,t)
    N = len(adj)
    original = [bfs(adj,u) for u in range(N)]
    old = [(x,y) for x,row in enumerate(adj) for y in row if x<y]
    for v in range(N,n):
        u = 0 if v==N else v-1
        adj.append({u})
        adj[u].add(v)
    assert len(adj)==n and max(map(len,adj))<=delta
    rows = [bfs(adj,u) for u in range(n)]
    assert all(rows[u][:N]==original[u] for u in range(N))
    assert all(min(row)==0 for row in rows)
    tau = [sum(row) for row in rows]
    before = [sum(row) for row in original]
    for u,v in old:
        assert abs(tau[u]-tau[v]) >= abs(before[u]-before[v])-(n-N)
    print('cap',delta,'target',n,'height bound',H,'cuts',sorted(cuts),'padding',n-N)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions')
    for delta in range(3,10):
        for n in range(2*delta*(delta-1)+2,2001):
            choose(delta,n)
    print('Orders through 2,000 for each degree cap 3..9 passed')
    for delta,n in [(3,75),(3,241),(3,639),(3,1080),(4,377),(4,810),
                    (5,468),(6,517),(7,613)]:
        padding(delta,n,True)
