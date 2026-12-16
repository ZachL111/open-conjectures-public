"""Exact supplementary checks. Run with Python >= 3.10, assertions enabled."""
from collections import Counter, deque
from itertools import combinations, product
from pathlib import Path
import runpy

cores = runpy.run_path(str(Path(__file__).with_name("cores.py")))


def expand(n, edges, Z, D, length):
    """Construct the actual graph, without using the predicted state counts."""
    adj = [set() for _ in range(n)]

    def new():
        adj.append(set())
        return len(adj) - 1

    def join(a, b):
        assert a != b and b not in adj[a]
        adj[a].add(b)
        adj[b].add(a)

    def path(a, b):
        for _ in range(length - 1):
            x = new()
            join(a, x)
            a = x
        join(a, b)

    assert length >= 9 and length % 2 and not Z & D
    for i, (x, y) in enumerate(edges):
        spine = [x] + [new() for _ in range(length - 1)] + [y]
        for k, (u, v) in enumerate(zip(spine, spine[1:]), 1):
            if i in Z and k == 3:
                a, b, c, d = [new() for _ in range(4)]
                for s, t in [(u,b),(u,d),(a,v),(a,b),(a,d),(c,v),(c,b)]:
                    path(s, t)
            else:
                join(u, v)
                if (i in D and k == 3) or (i in Z and k == 6):
                    path(u, v)
    return adj


def geometry(adj, length):
    """Check connectivity, two-colorability, degree and absence of short cycles."""
    color = {0: 0}
    todo = [0]
    for i in todo:
        for j in adj[i]:
            if j not in color:
                color[j] = 1 - color[i]
                todo.append(j)
            assert color[j] != color[i]
    assert len(todo) == len(adj) and all(2 <= len(row) <= 3 for row in adj)
    # In a connected graph each component after deleting a vertex
    # contains a former neighbor. Search until all neighbors are reached.
    assert len(adj) >= 3
    for gone, neighbors in enumerate(adj):
        targets = set(neighbors)
        first = targets.pop()
        seen, todo = {gone, first}, [first]
        for i in todo:
            for j in adj[i]:
                if j not in seen:
                    seen.add(j)
                    todo.append(j)
                    targets.discard(j)
            if not targets:
                break
        assert not targets
    for root in range(len(adj)):
        distance = {root: 0}
        parent = {root: None}
        queue = deque([root])
        while queue:
            i = queue.popleft()
            if 2 * distance[i] >= length:
                continue
            for j in adj[i]:
                if j not in distance:
                    distance[j] = distance[i] + 1
                    parent[j] = i
                    queue.append(j)
                elif parent[i] != j:
                    assert distance[i] + distance[j] + 1 >= length


def enumerate_pm(adj):
    """Exhaust by pairing a vertex of minimum remaining degree."""
    cols = [sum(1 << j for j in row) for row in adj]
    picked = []

    def search(remaining):
        if not remaining:
            yield frozenset(picked)
            return
        best = len(cols) + 1
        unvisited = remaining
        while unvisited:
            low = unvisited & -unvisited
            i = low.bit_length() - 1
            options = cols[i] & remaining
            cnt = options.bit_count()
            if cnt < best:
                u, neighbors, best = i, options, cnt
                if best <= 1:
                    break
            unvisited ^= low
        while neighbors:
            bit = neighbors & -neighbors
            v = bit.bit_length() - 1
            picked.append((min(u, v), max(u, v)))
            yield from search(remaining ^ bit ^ (1 << u))
            picked.pop()
            neighbors ^= bit

    ans = list(search((1 << len(adj)) - 1))
    assert ans and len(set(ans)) == len(ans)
    assert set().union(*ans) == {(u,v) for u,row in enumerate(adj) for v in row if u<v}
    assert not set.intersection(*map(set, ans))
    return ans


def requirements(matches, Z=frozenset(), D=frozenset(), signed=False):
    g, c = set(), set()
    for m, n in combinations(matches, 2):
        if Z & (m ^ n):
            continue
        g.add(m ^ n)
        for one, other in ((m-n, n-m), (n-m, m-n)):
            if one & D:
                continue
            row = {(e, 1) for e in one}
            if signed:
                row.update((e, -1) for e in other)
            c.add(frozenset(row))
    return g,c


def exact_min(rows):
    """Compress identical test columns and discard redundant requirements."""
    labels = {}
    for i, row in enumerate(rows):
        for e in row:
            labels[e] = labels.get(e, 0) | (1 << i)
    rows = {frozenset(labels[e] for e in row) for row in rows}
    reduced = []
    for row in sorted(rows, key=len):
        if not any(prev <= row for prev in reduced):
            reduced.append(row)
    return cores['transversal'](reduced)


def test_prices():
    C4 = [(0,1),(1,2),(2,3),(0,3)]
    theta = [(0,1),(0,2),(2,3),(3,1),(0,4),(4,5),(5,1)]
    k33 = list(product(range(3),range(3,6)))
    trials = [(C4, pattern) for pattern in product('oZD', repeat=4)
              if pattern.count('Z') <= 1]
    trials += [(theta, p) for p in ['ooooooo','Doooooo','Zoooooo','oZDoooo','DoDooDo','ooZoZoo']]
    trials += [(k33, p) for p in ['ooooooooo','Doooooooo','Zoooooooo','DoDoooooo','oZDoooooo']]
    high, pairs = 0, Counter()
    for edges, pattern in trials:
        assert len(edges) == len(pattern)
        n = 1 + max(max(e) for e in edges)
        Z = {i for i, t in enumerate(pattern) if t == 'Z'}
        D = {i for i, t in enumerate(pattern) if t == 'D'}
        orig = [set() for _ in range(n)]
        for u,v in edges:
            orig[u].add(v)
            orig[v].add(u)
        ids = {tuple(sorted(e)):i for i,e in enumerate(edges)}
        base = [frozenset(ids[e] for e in m) for m in enumerate_pm(orig)]
        g,c = map(exact_min, requirements(base,Z,D,True))
        pred = (3*len(Z)+len(D)+g, 5*len(Z)+2*len(D)+c)
        for length in (9, 11):
            adj = expand(n, edges, Z, D, length)
            geometry(adj, length)
            matchings = enumerate_pm(adj)
            got = tuple(map(exact_min, requirements(matchings)))
            assert got == pred, (edges, pattern, length, pred, got)
            pairs[length] += 1
            high = max(high, len(adj))
    print("Expanded graphs solved from all perfect matchings =", dict(pairs))
    print("Largest order in expanded optimum checks =", high)


def test_subdivision():
    costs = []
    for split in (False, True):
        adj = [set() for _ in range(8 if split else 6)]
        edges = set(product(range(3),range(3,6)))
        if split:
            edges.remove((0,3))
            edges.update([(0,6),(6,7),(3,7)])
        for i,j in edges:
            adj[i].add(j)
            adj[j].add(i)
        pm = enumerate_pm(adj)
        diag = {(0,6) if split else (0,3), (1,4), (2,5)}
        assert len(pm) == 6
        costs.append(tuple(exact_min(requirements(pm,D=d)[1]) for d in (set(),diag)))
    assert costs == [(6,4),(5,3)]
    print("K3,3 before and after one subdivision by two vertices (cf, extension) =", costs)


def verify_coverage(adj):
    """Exhibit one matching and a cycle flip for each edge outside it."""
    white = {0}
    seen, order = {0}, [0]
    for i in order:
        for j in adj[i] - seen:
            seen.add(j)
            order.append(j)
            if i not in white:
                white.add(j)
    assert len(seen) == len(adj)
    assert all((i in white) != (j in white) for i in seen for j in adj[i])
    mate = {}
    for start in sorted(white):
        # Search for an alternating path to a free black vertex.
        pred, todo = {}, [start]
        endpoint = None
        for x in todo:
            for y in adj[x]:
                if y in pred:
                    continue
                pred[y] = x
                if y not in mate:
                    endpoint = y
                    break
                todo.append(mate[y])
            if endpoint is not None:
                break
        assert endpoint is not None
        while True:
            x = pred[endpoint]
            old = mate.get(x)
            mate[x] = endpoint
            mate[endpoint] = x
            if old is None:
                break
            endpoint = old
    assert all(mate[i] in adj[i] and mate[mate[i]] == i for i in seen)
    # Each directed step uses a free edge followed by its matching edge.
    out = {u: {mate[b] for b in adj[u] if b != mate[u]} for u in white}
    for u in white:
        for v in out[u]:
            pred, todo = {v: None}, [v]
            for x in todo:
                if u in pred:
                    break
                for y in out[x]:
                    if y not in pred:
                        pred[y] = x
                        todo.append(y)
            assert u in pred
            path = [u]
            while path[-1] != v:
                path.append(pred[path[-1]])
            path.reverse()
            # Rotate partners on that directed cycle. All other edges stay.
            assert len(set(path)) == len(path)
            assert all(mate[b] in adj[a] for a,b in zip(path,path[1:]+path[:1]))
    return sum(map(len,adj))//2


def test_full():
    counts = []
    for (na,p,ca,_), (nb,q,cb,_) in cores["splice_inputs"]():
        A = cores["build"](na,p,ca,False,raw=True)
        B = cores["build"](nb,q,cb,True,raw=True)
        adj, _, Z, D = cores["splice"](A,B)
        E = [(x,y) for x,r in enumerate(adj) for y in sorted(r) if x<y]
        z = {i for i,e in enumerate(E) if e in Z}
        d = {i for i,e in enumerate(E) if e in D}
        assert len(z) == len(Z) and len(d) == len(D)
        large = expand(len(adj), E, z, d, 9)
        geometry(large, 9)
        assert max(map(len, large)) == 3
        total = verify_coverage(large)
        assert len(large) == len(adj)+8*len(E)+(4+7*8+8)*len(z)+8*len(d)
        counts.append((len(large),total))
    print("2-connected full graphs (vertices, edges checked for matching coverage) =", counts)



if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    test_subdivision()
    test_prices()
    cores['run_core_checks']()
    cores['run_splice_checks']()
    test_full()
    print("All checks passed.")

