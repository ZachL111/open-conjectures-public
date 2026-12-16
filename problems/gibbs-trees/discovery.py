"""Check ordered agreement of a conductance walk and Prim on complete graphs.

Start both algorithms at vertex 0. The walk must discover each new vertex
along the exact edge chosen at that step of Prim. Edge ranks are zero-based
in increasing cost order. All probabilities use integer ratios.

The test compares forward unit-current calculations with a backward killed
Markov chain. A separate Kruskal merge tree checks the positions and types
of adjacent ranks that compete at the same Prim step.
"""
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations, permutations


L = 20                  # ordinary gap in base-two weight exponents


def prim(n, edges):
    """Return the vertex order, each selected rank and its boundary."""
    order = [0]
    chosen, cuts = [], []
    for _ in range(n-1):
        cut = {i: (u, v) if u in order else (v, u)
               for i, (u, v) in enumerate(edges) if (u in order) != (v in order)}
        f = min(cut)
        last = order[-1]
        # Vertices reached from last by earlier Prim edges of rank < f.
        connected = {last}
        for _ in range(len(order)-1):
            for i in chosen:
                if i < f and connected.intersection(edges[i]):
                    connected.update(edges[i])
        assert cut[f][0] in connected
        if f+1 in cut:
            assert cut[f+1][0] in connected
        chosen.append(f)
        cuts.append(cut)
        order.append(cut[f][1])
    return order, chosen, cuts


def kruskal(n, edges):
    """Order the two children of each merge by their point of entry."""
    parts = {frozenset([x]) for x in range(n)}
    splits = {}
    for i, (u, v) in enumerate(edges):
        a = next(s for s in parts if u in s)
        b = next(s for s in parts if v in s)
        if a != b:
            parts.remove(a)
            parts.remove(b)
            parts.add(a | b)
            splits[a | b] = (i, a, b)

    order, ranks = [], []
    active, sibling = set(), set()

    def visit(s, entry):
        if len(s) == 1:
            assert entry in s
            order.append(entry)
            return
        f, a, b = splits[s]
        x, y = edges[f]
        if entry in b:
            a, b = b, a
            x, y = y, x
        assert entry in a and x in a and y in b
        visit(a, entry)
        ranks.append(f)
        if f+1 < len(edges):
            u, v = edges[f+1]
            if v in a:
                u, v = v, u
            if u in a and v not in order:
                active.add(f)
                if v in b:
                    sibling.add(f)
        visit(b, y)

    visit(frozenset(range(n)), 0)
    return order, ranks, active, sibling


def voltages(visited, w):
    """Ground the exterior and inject a unit at the latest vertex."""
    k = len(visited)
    a = [[sum(w[x]) if x == y else -w[x][y] for y in visited]
         + [int(x == visited[-1])] for x in visited]
    # Fraction-free forward elimination on a positive definite matrix.
    prev = 1
    for i in range(k):
        d = a[i][i]
        assert d > 0
        for j in range(i+1, k):
            for h in range(i+1, k+1):
                num = d*a[j][h] - a[j][i]*a[i][h]
                assert num % prev == 0
                a[j][h] = num // prev
        prev = d
    v = {}
    for i in reversed(range(k)):
        r = a[i][k] - sum(a[i][j]*v[visited[j]] for j in range(i+1, k))
        v[visited[i]] = Q(r, a[i][i])
    assert min(v.values()) > 0 and max(v.values()) == v[visited[-1]]
    for x, y in combinations(visited, 2):
        assert w[x][y]*abs(v[x]-v[y]) <= 1
    return v


def killed(order, chosen, edges, w):
    """Backward success probability using only transition probabilities.

    Each wrong exit kills the walk. The correct exit earns the probability
    of success from the next stage. Removing an internal state incorporates
    its self-loops by a geometric sum.
    """
    future = Q(1)
    for k in reversed(range(1, len(order))):
        visited = order[:k]
        f = edges[chosen[k-1]]
        p, reward = [], []
        for x in visited:
            d = sum(w[x])
            p.append([Q(w[x][y], d) for y in visited])
            reward.append(Q(w[x][order[k]], d)*future if x in f else Q(0))
        for z in range(k-1):
            assert p[z][z] < 1
            for i in range(z+1, k):
                factor = p[i][z]/(1-p[z][z])
                reward[i] += factor*reward[z]
                for j in range(z+1, k):
                    p[i][j] += factor*p[z][j]
        assert p[-1][-1] < 1
        future = reward[-1]/(1-p[-1][-1])
    return future


def check_order(n, edges):
    order, chosen, cuts = prim(n, edges)
    seq, ranks, active, sibling = kruskal(n, edges)
    assert (seq, ranks) == (order, chosen)
    jset = {f for f, cut in zip(chosen, cuts) if f+1 in cut}
    assert active == jset
    # The next edge joins the two merging components exactly when
    # it is a competing edge omitted from the final tree.
    assert sibling == {f for f in jset if f+1 not in chosen}

    m = len(edges)
    # Dense controls, then a single close gap at each possible index.
    for pair in [None, *range(m-1)]:
        weight = [1]*m
        for i in reversed(range(m-1)):
            weight[i] = weight[i+1] << (1 if pair is None or pair == i else L)
        w = [[0]*n for _ in range(n)]
        for (x, y), a in zip(edges, weight):
            w[x][y] = w[y][x] = a

        success = Q(1)
        for k, (f, cut) in enumerate(zip(chosen, cuts), 1):
            v = voltages(order[:k], w)
            assert sum(weight[i]*v[x] for i, (x, _) in cut.items()) == 1
            prob = weight[f]*v[cut[f][0]]
            vmax = v[order[k-1]]
            assert 0 < prob <= 1 and weight[f]*vmax <= n+1
            if pair is not None:
                close = f == pair and f in jset
                if close:
                    for g in (f, f+1):
                        assert weight[f]*(vmax-v[cut[g][0]]) <= Q(n, 1 << L)
                target = Q(2, 3) if close else Q(1)
                assert abs(prob-target) <= Q(m*(n+1), 1 << L)
            success *= prob
        assert success == killed(order, chosen, edges, w)
        if pair is not None:
            target = Q(2, 3) if pair in jset else Q(1)
            assert abs(success-target) <= Q(n*m*(n+1), 1 << L)
    return len(jset), len(sibling)


def orders(n):
    edges = tuple(combinations(range(n), 2))
    if n <= 4:
        yield from permutations(edges)
        return
    for seed in range(8):
        def key(edge):
            u, v = edge
            return sha256(f"order/{n}/{seed}/{u}/{v}".encode("ascii")).digest()
        yield tuple(sorted(edges, key=key))


def main():
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled.")
    print("n orders dense_tests isolated_pairs active same_merge later_component")
    for n in range(2, 8):
        data = list(orders(n))
        assert len(data) == len(set(data))
        pairs = len(data)*(len(data[0])-1)
        active = merged = 0
        for edges in data:
            count, direct = check_order(n, edges)
            active += count
            merged += direct
        print(n, len(data), len(data), pairs, active, merged, active-merged)
    print("Ordered walk and Prim checks passed.")


if __name__ == "__main__":
    main()
