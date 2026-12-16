"""Stress-test the parallel-tree construction with exact graph distances."""
from collections import deque


def bfs(adjacency, start):
    dist = [-1]*len(adjacency)
    dist[start] = 0
    q = deque([start])
    while q:
        u = q.popleft()
        for v in adjacency[u]:
            if dist[v] == -1:
                dist[v] = 1 + dist[u]
                q.append(v)
    return dist


def cut(k, depth):
    """A fixed interval, or an explicit set of separator depths."""
    return depth > 0 and (depth % k == 0 if isinstance(k, int) else depth in k)


def order(delta, k, t):
    """Number of vertices for t branching nodes in breadth-first order."""
    b = delta-1
    j = 0
    start, size = 0,1
    for level in range(t):
        if start >= t:
            break
        if cut(k, level):
            j += min(t-start, size)
        start, size = start+size, size*b
    return 2*t + 2*delta*((b-1)*t+1) + (4+2*delta*(2*delta-5))*j


def build(delta, k, t):
    """Zero-based heap labels. An internal index i has children bi+1,...,bi+b."""
    assert delta >= 3 and (isinstance(k,set) or k >= 1) and t >= 1
    b = delta-1
    adj, ranges, depths, connectors = [], [], [], {}

    def nodes(num):
        start = len(adj)
        adj.extend(set() for _ in range(num))
        return list(range(start,start+num))

    def edge(u,v):
        assert u != v and v not in adj[u]
        adj[u].add(v)
        adj[v].add(u)

    def cap(u,v):
        left, right = nodes(delta), nodes(delta)
        for a in left:
            for c in right:
                if a != left[0] or c != right[0]:
                    edge(a,c)
        edge(u,left[0])
        edge(v,right[0])

    def separator(u,v,i):
        a,b1,c,d = nodes(4)
        for p,q in ((a,b1),(a,c),(c,d),(u,a),(v,b1)):
            edge(p,q)
        cap(b1,d)
        for _ in range(delta-3):
            cap(a,b1)
            cap(c,d)
        connectors[i] = (a,b1,c,d)
        return c,d

    pairs = []
    for i in range(b*t+1):
        start = len(adj)
        if i == 0:
            h = 0
        else:
            parent = (i-1)//b
            h = depths[parent]+1
            u,v = pairs[parent]
            if i < t and cut(k, h):
                u,v = separator(u,v,i)
        if i < t:
            a,b1 = nodes(2)
            if i:
                edge(a,u)
                edge(b1,v)
            pairs.append((a,b1))
        else:
            cap(u,v)
        depths.append(h)
        ranges.append(range(start,len(adj)))
    assert len(adj) == order(delta,k,t)
    assert [len(v) for v in adj] == [delta-1]*2 + [delta]*(len(adj)-2)
    return adj, ranges, depths, connectors, pairs


def check(delta,k,t):
    adj, ranges, depths, connectors, pairs = build(delta,k,t)
    n,b = len(adj), delta-1
    edges = [(u,v) for u,row in enumerate(adj) for v in row if u<v]
    d0,d1 = bfs(adj,0),bfs(adj,1)
    assert min(d0) == 0
    height = [min(x,y+1) for x,y in zip(d0,d1)]
    assert all(abs(height[u]-height[v]) == 1 for u,v in edges)
    assert all(height[v] == height[u]+1 for u,v in pairs)
    for a,b1,c,d in connectors.values():
        assert (bfs(adj,a)[c],bfs(adj,a)[d],bfs(adj,b1)[c],bfs(adj,b1)[d]) == (1,2,2,3)
    by_vertex = [i for i,row in enumerate(ranges) for _ in row]
    # Charge all edges of a block to its child index, including incoming links.
    eowners = [max(by_vertex[u],by_vertex[v]) for u,v in edges]
    orientation = [(u,v) if height[u]<height[v] else (v,u) for u,v in edges]
    counts = [0]*len(edges)
    exposure = []
    # The exceptional cells and ancestor route are calculated solely from indices.
    for x in range(n):
        dist = bfs(adj,x)
        branch = by_vertex[x]
        i = branch if branch < t else (branch-1)//b
        path = {i}
        cuts = []
        while i:
            if i in connectors:
                cuts.append(i)
            i = (i-1)//b
            path.add(i)
        source_in_connector = branch in connectors and x < pairs[branch][0]
        if source_in_connector:
            assert cuts[0] == branch
            cuts.pop(0)
        top = cuts[0] if cuts else 0
        for j,(a,b1,c,d) in connectors.items():
            if j in cuts:
                assert dist[b1] == dist[a]+1
            elif not (j==branch and source_in_connector):
                assert dist[d] == dist[c]+1
        bad = 0
        for j,(u,v) in enumerate(orientation):
            assert abs(dist[u]-dist[v]) == 1
            if dist[u] > dist[v]:
                bad += 1
                counts[j] += 1
                i = eowners[j]
                if i not in path:
                    # Non-route exceptions must be in the source's local cell
                    # or one of its immediately incident separators or caps.
                    if i and (i in connectors or i>=t):
                        i = (i-1)//b
                    while i and i not in connectors:
                        i = (i-1)//b
                    allowed = {top}
                    if source_in_connector:
                        allowed.add(branch)
                    assert i in allowed, (delta,k,t,x,j,u,v,branch,top,i,allowed)
        exposure.append(bad)
    mo = sum(abs(n-2*count) for count in counts)
    assert delta*n*n - 2*mo <= 2*n + 4*sum(exposure)
    print(delta,k,t,n,len(connectors),max(exposure),sum(exposure),mo)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    print("Delta k t n separators max_bad sum_bad Mo")
    for params in [(3,1,1),(3,1,5),(3,2,16),(3,2,41),(3,3,67),(3,1,22),
                   (3,2,88),(4,1,21),(4,2,32),(5,1,8),(5,2,25),(6,1,7),(7,2,10)]:
        check(*params)
