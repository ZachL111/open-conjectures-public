"""Build and check actual extremizers by adjacency lists. Python 3.9+."""
from collections import Counter, deque
import sys
from bounds import U, V, floor_radius, D, L, G, Q, c, gain, f


def band(n, d):
    if not d >= 8 or n <= d:
        raise ValueError('Require d>=8 and n>=d+1')
    R, eps = divmod(d, 2)
    lo, hi = 0, 2*R+4
    while lo < hi:
        mid = (lo+hi)//2
        if U(mid, R, eps) >= n:
            hi = mid
        else:
            lo = mid+1
    if R < floor_radius(lo, eps) or U(lo, R, eps) < n:
        raise ValueError('Outside theorem range')
    return lo


def make(n, d, force_subcubic=False):
    R, eps = divmod(d, 2)
    b = band(n, d)
    edges = []
    if n == 2*d+1 and not force_subcubic:
        return [(i,(i+1) % n) for i in range(n)], 'cycle'
    if b <= 1:
        edges.extend((i,i+1) for i in range(d))
        for v in range(d+1, n):
            edges.append((R if v == d+1 else v-1, v))
        return edges, 'one' if b else 'path'
    special = b >= 4 and n <= V(b, R, eps) and not force_subcubic
    q = b-4 if special else b
    max_n = V(b, R, eps) if special else U(b, R, eps)
    # The first two flagged rays, one on each side, stay at full length.
    if eps:
        edges.append((0, 1))
    queue = deque((v, 0, True) for v in range(1+eps))
    arms = []
    fresh = 1+eps
    while queue:
        v, level, flagged = queue.popleft()
        degree = 4 if special and v < 2 else 3
        children = degree - int(bool(v or eps))
        keep = 2 if not v and not eps else int(flagged)
        for i in range(children):
            if fresh < q:
                edges.append((v, fresh))
                queue.append((fresh, level+1, i < keep))
                fresh += 1
            else:
                arms.append((v, R-level, i < keep))
    surplus = max_n-n
    assert surplus >= 0 and sum(a[2] for a in arms)==2
    assert fresh+sum(a[1] for a in arms)==max_n
    for v, length, protected in arms:
        if not protected:
            shorten = min(surplus, length-2)
            length -= shorten
            surplus -= shorten
        assert length >= 2
        for _ in range(length):
            edges.append((v, fresh))
            v = fresh
            fresh += 1
    assert surplus == 0 and fresh == n
    return edges, 'pair' if special else 'subcubic'


def bfs(graph, root):
    ds = [-1]*len(graph)
    ds[root] = 0
    todo = [root]
    for u in todo:
        for v in graph[u]:
            if ds[v] < 0:
                ds[v] = ds[u]+1
                todo.append(v)
    assert len(todo) == len(graph)
    return todo[-1], ds[todo[-1]]


def check(n, d, force_subcubic=False):
    edges, name = make(n, d, force_subcubic)
    g = [[] for _ in range(n)]
    for u, v in edges:
        assert u != v
        g[u].append(v)
        g[v].append(u)
    assert all(len(set(a)) == len(a) for a in g)
    deg = list(map(len, g))
    v, distance = bfs(g, 0)
    if name == 'cycle':
        assert all(x == 2 for x in deg) and distance == d
        expected = n*c
    else:
        assert len(edges)==n-1 and bfs(g, v)[1]==d
        b = band(n, d)
        expected = n*c-G
        if b:
            expected = expected+b*D+L
        if n == d+2:
            expected = expected+Q
        if name == 'pair':
            expected = expected-gain
            assert deg.count(4) == 2 and deg.count(3) == b-6
            high = [i for i, x in enumerate(deg) if x == 4]
            assert high[1] in g[high[0]]
            assert all(deg[w] >= 3 for i in high for w in g[i])
        else:
            assert deg.count(3) == b and max(deg) <= 3
    pairs = Counter((min(deg[u], deg[v]), max(deg[u], deg[v])) for u,v in edges)
    actual = 0*c
    for pair, mult in pairs.items():
        actual = actual + mult*f(*pair)
    assert actual.lo <= expected.hi and expected.lo <= actual.hi
    return name, actual, pairs


def tests():
    counts = Counter()
    for eps in (0, 1):
        for R in range(4, 26):
            for b in range(0, 2*R+1):
                if floor_radius(b, eps)>R:
                    break
                bottom = U(b-1,R,eps)+1 if b else 2*R+eps+1
                for n in range(bottom, U(b,R,eps)+1):
                    assert band(n, 2*R+eps)==b
                    counts[check(n, 2*R+eps)[0]] += 1
        for b in (4, 7, 21, 54, 94, 132, 133, 144, 165, 192, 256, 288, 384, 513):
            first = floor_radius(b, eps)
            width = V(b, first, eps)-U(b-1,first,eps)
            for R in sorted({first, first+max(0,width-1), first+max(0,width)}):
                low, high = U(b-1,R,eps)+1, U(b,R,eps)
                v = V(b,R,eps)
                for n in sorted({low, high, v, v+1}):
                    if low <= n <= high:
                        kind, actual, _ = check(n, 2*R+eps)
                        counts[kind] += 1
                        if kind == 'pair':
                            competitor = check(n, 2*R+eps, True)[1]
                            assert actual.hi < competitor.lo
    print('constructed graphs by type', sorted(counts.items()))
    for n, d in ((11179,176), (16523,209)):
        kind, val, pairs = check(n,d)
        print(n, d, 'band', band(n,d), kind, val, sorted(pairs.items()))
        assert kind == 'pair' and check(n+1,d)[0] == 'subcubic'


if __name__ == '__main__':
    if len(sys.argv) == 3:
        n, d = map(int, sys.argv[1:])
        print('band', band(n,d), check(n,d))
    else:
        tests()
