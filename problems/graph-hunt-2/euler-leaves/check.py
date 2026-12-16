"""Exact small checks against all labeled graphs and admissible Prüfer degree multisets."""
from itertools import combinations
from solver import best,dp,f,greedy,minimum,scale,sign,total


def graph_score(n,edges):
    neighbors = [set() for _ in range(n)]
    for u,v in edges:
        neighbors[u].add(v)
        neighbors[v].add(u)
    reachable = {0}
    while True:
        vertices = reachable.union(*(neighbors[v] for v in reachable))
        if vertices == reachable:
            break
        reachable = vertices
    if len(reachable) != n:
        return None
    deg = list(map(len,neighbors))
    return deg.count(1), total(*(f(deg[u],deg[v]) for u,v in edges))


def small_graphs():
    count = 0
    for n in range(1,7):
        pairs = list(combinations(range(n),2))
        seen = set()
        for mask in range(1<<len(pairs)):
            edges = [e for j,e in enumerate(pairs) if mask & (1<<j)]
            result = graph_score(n,edges)
            if result is None:
                continue
            count += 1
            k,score = result
            answer = minimum(n,k)
            if score == answer:
                seen.add(k)
                if k>=2:
                    assert len(edges)==n-1
            else:
                assert sign(total(score,scale(-1,answer))) == 1
        expected = {0} if n==1 else {2} if n==2 else {0,2} if n==3 else set(range(n))
        assert expected == seen
    print(count,"connected labeled graphs of orders 1..6 passed")


def partitions(p,M,lo=2):
    if p==0:
        if not M:
            yield []
        return
    for a in range(lo, M//p+1):
        for tail in partitions(p-1,M-a,a):
            yield [a]+tail


def realize(core):
    vertices,edges = [],[]
    def walk(tree,parent=None):
        d,children = tree
        u = len(vertices)
        vertices.append(u)
        if parent is not None:
            edges.append((parent,u))
        for child in children:
            walk(child,u)
        leaves = d - len(children) - int(parent is not None)
        assert leaves>=0
        for _ in range(leaves):
            edges.append((u,len(vertices)))
            vertices.append(len(vertices))
    walk(core)
    return graph_score(len(vertices),edges)


def dp_checks():
    count = 0
    for p in range(1,7):
        for k in range(2,14):
            M = 2*p-2+k
            score,core = dp(p,M,False)
            assert realize(core) == (k,score)
            assert score == minimum(p+k,k)
            count += 1
    print(count,"unpruned core recurrences and realizations passed")
    count = 0
    for n in range(3,34):
        for k in range(2,n):
            p,M=n-k,2*n-2-k
            answer = best((greedy(a),a) for a in partitions(p,M))
            assert answer[0] == minimum(n,k)
            count += 1
    print(count,"degree partition comparisons through order 33 passed")
    for p in (18,19):
        M = 16*p
        k = M-2*p+2
        score,core = dp(p,M)
        assert realize(core) == (k,score)
        uniform = greedy([16]*p)
        assert sign(total(uniform,scale(-1,score))) > 0
        assert score == minimum(p+k,k)
        print((p+k,k),score,"strictly beats balanced interior")


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions")
    small_graphs()
    dp_checks()
