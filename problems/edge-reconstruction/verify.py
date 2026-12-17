"""Independent finite checks for the edge reconstruction draft, Python 3.10+."""
from fractions import Fraction as F
from itertools import combinations, permutations
from math import comb, factorial, prod
from collections import Counter


def budgets():
    # Rational bounds for e and ln 2 from their positive series.
    elo = sum(F(1, factorial(i)) for i in range(10))
    ehi = elo + F(2, factorial(10))
    lo = sum(F(2, (2*i+1)*3**(2*i+1)) for i in range(9))
    assert elo > F(2718, 1000) and ehi < F(2719, 1000) and lo > F(693, 1000)
    D = 2**18
    assert 8+2*18+18+4 <= 4*18
    assert 1/(256*lo) < F(1,100)
    assert 4**5 > 4*3**5
    assert 1/(1-F(19,36)) < F(17,8)
    assert F(17,8)*(1+F(1,29)) < 3
    assert F(17,8)*F(19,18)*4 < 9
    assert F(17,2)*ehi*37/D < F(4,1000)
    assert (F(3,29)+F(67,2))/(1-F(44,1000)) < 36
    assert 2/(F(2,7)-F(1,100)) < 8
    assert 2**8 > 3**5  # log 3 < 8/5
    assert F(8,5)/(F(1,5)-F(1,100)) < 9
    assert 1/(F(35,100)*F(99,100)) < 3
    assert 16*D*49**1000 < 50**1000
    assert 1/(elo*lo) < F(532,1000) and 4/(elo*lo)**2 < F(114,100)
    assert F(532,1000)*19+F(114,100) < F(23,2)
    loss = F(14718, D)
    assert loss == F(F(23,2)*35*36+228,D) and loss < F(57,1000)
    assert 58**50 < 2**293 and ehi**20 < 2**29
    assert 1+F(29,2**29)+F(586,100)+19+F(29,20) < F(2732,100)
    assert 29*F(943,1000) > F(2732,100)
    assert 1/(29*lo) < F(1,20)
    print(f"All rational budget checks passed. Combined loss bound = {loss}.")


def words():
    # Verify the Leja diagonal exactly in Z[x]/(x^(n/2)+1).
    n = 128
    def mul(a, b):
        c = [0]*(n//2)
        for i, x in enumerate(a):
            if x:
                for j, y in enumerate(b):
                    c[(i+j) % (n//2)] += x*y*(1 if i+j < n//2 else -1)
        return c
    def z(i):
        return [int(k == i % (n//2))*(1 if i % n < n//2 else -1)
                for k in range(n//2)]
    def diff(a, b):
        return [x-y for x, y in zip(z(a), z(b))]
    points = [int(f"{k:07b}"[::-1], 2) for k in range(n)]
    power = 1
    for j, a in enumerate(points):
        norm = z(0)
        for b in points[:j]:
            norm = mul(norm, mul(diff(a, b), diff(-a, -b)))
        assert norm == [4**j.bit_count()]+[0]*(n//2-1)
        power *= norm[0]
        assert power >= factorial(j+1)
    print(f"Verified {n} Vandermonde diagonal norms and cumulative factorial bounds.")
    tested = 0
    for j in range(1, 14):
        T = 2**j
        prefix = [0]
        for v in range(2*T):
            prefix.append(prefix[-1]+v.bit_count())
        for u in range(T, 2*T):
            if u < 3*T//2:
                start, end = 3*T//4, T
            else:
                start, end = T, 3*T//2
            assert (u+1)//2 <= start < end <= u
            total = prefix[u-start+1]-prefix[u-end+1]
            if u<64:
                assert 2**(7*total) > (1+u)**(2*(end-start))
            else:
                assert 7*total >= 2*(j+1)*(end-start)
            tested += 1
    print(f"Validated {tested} offset averages with integer popcounts.")


def connected_sets(vertices, adj):
    pending = set(vertices)
    while pending:
        block = {pending.pop()}
        stack = list(block)
        while stack:
            fresh = adj[stack.pop()] & pending
            pending -= fresh
            block |= fresh
            stack.extend(fresh)
        yield block


def graphs():
    count = levels = groups = 0
    for n in range(2, 6):
        vertices = set(range(n))
        universe = list(combinations(range(n), 2))
        for m in range(n-1, len(universe)+1):
            for edges in combinations(universe, m):
                adj = [set() for _ in vertices]
                for i, j in edges:
                    adj[i].add(j)
                    adj[j].add(i)
                if len(list(connected_sets(vertices, adj))) != 1:
                    continue
                count += 1
                degree = list(map(len, adj))
                order = lambda v: (degree[v], v)
                tree = [set() for _ in vertices]
                for i, j in sorted(edges, key=lambda e: sorted(map(order, e), reverse=True)):
                    if j not in next(c for c in connected_sets(vertices, tree) if i in c):
                        tree[i].add(j)
                        tree[j].add(i)
                divisor = 1
                used = set()
                D = 1  # small test thresholds, so the levels are nonempty
                while D <= max(degree):
                    levels += 1
                    high = {v for v in vertices if degree[v] >= D}
                    low = vertices-high
                    actual = list(connected_sets(low, adj))
                    span = list(connected_sets(low, tree))
                    assert all(c in span for c in actual)
                    bridges = 0
                    types = Counter()
                    for c in actual:
                        contacts = [w for v in c for w in tree[v] & high]
                        if len(contacts) > 1:
                            bridges += 1
                            continue
                        parent = min(set.union(*(adj[v] for v in c)) & high, key=order)
                        assert contacts == [parent]
                        if degree[parent] >= 2*D:
                            continue
                        rep = max(c, key=order)
                        assert rep not in used
                        used.add(rep)
                        code = min((tuple(tuple(sorted(adj[v]&high)) for v in p),
                                    tuple(j in adj[i] for i, j in combinations(p, 2)))
                                   for p in permutations(c))
                        types[code] += 1
                    assert bridges < len(high)
                    divisor *= prod(factorial(k) for k in types.values())
                    groups += len(types)
                    D *= 2
                aut = sum(all(p[j] in adj[p[i]] for i, j in edges)
                          for p in permutations(range(n)))
                assert aut % divisor == 0
    assert count == 1+4+38+728
    print(f"Checked all {count} connected labeled graphs on 2 to 5 vertices.")
    print(f"Checked tree structure at {levels} levels and {groups} component types.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions for these checks.")
    budgets()
    words()
    graphs()
