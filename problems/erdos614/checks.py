"""Finite diagnostics for the path argument on 21, 27, 33 and 39 vertices.

Python 3.10+ with assertions enabled. No third-party packages.
"""
from itertools import combinations, product


def union(m, paths):
    """Test connectivity, degree, and order using just the edge list."""
    adj = {}
    for path in paths:
        for x, y in zip(path, path[1:]):
            assert x != y
            adj.setdefault(x, set()).add(y)
            adj.setdefault(y, set()).add(x)
    assert len(adj) == m
    assert min(map(len, adj.values())) >= 2
    assert sum(map(len, adj.values())) == 2 * (m + 1)
    todo = [next(iter(adj))]
    reached = set()
    while todo:
        x = todo.pop()
        if x not in reached:
            reached.add(x)
            todo.extend(adj[x] - reached)
    assert reached == set(adj)


def fresh(path, tag):
    return [path[0], *((tag, i) for i in range(len(path) - 2)), path[-1]]


def splits(s, deficits):
    m = 3 * s
    p = s - max(deficits) - 1
    assert 2*p <= (m+1)//2 and (s+1)//2 <= p
    assert {s-i for i in range(1, s+1) if 2*i > (m+1)//2} == set(deficits)
    count = 0
    for j in range(3, (m + 1) // 2 + 1):
        t = m + 1 - 2 * j
        assert t >= 0 and t % 2 == 0
        path = list(range(t + 1))
        c1 = [0] + [('a', i) for i in range(j - 1)] + [0]
        c2 = [t] + [('b', i) for i in range(j - 1)] + [t]
        union(m, (path, c1, c2))
        count += 1
    for a in deficits:
        if a == 0:
            base, comp = s-1, s+1
        else:
            h = s-a
            base = s-4*a-1
            comp = 2*h-base
            assert base > 0
            for j in range(1, h):
                x = (h-base)//2 + j
                y = comp - x
                assert base + max(0, x-p) + max(0, y-p) <= s-a-1
        path = list(range(base + 1))
        other = [0] + [None] * (comp - 1) + [base]
        union(m, (path, fresh(other, 'a'), fresh(other, 'b')))
        count += 1
    # Cut points on the (s+1)-edge complement and the cost of both pieces.
    for i in range(1, s+1):
        for l, r in ((0, i), (i, s+1)):
            assert r-l <= s
            if r-l <= p:
                continue
            # Case one: remove the outer edge. Case two: keep one
            # of the extreme h-arcs and trim at most one edge.
            assert len(set(range(l, r)) - set(range(1, s))) <= 1
            assert min(len(set(range(l, r)) - set(range(j, j+s-1)))
                       for j in (0, 2)) <= 1
            # Case three: the entire piece lies in a clean s-arc.
            assert any(j <= l and r <= j+s for j in (0, 1))
    return count


def conflicts(s, deficits):
    """Construct graph witnesses for every excluded pair of arc statuses."""
    n = 2*s

    def arc(i, length):
        return [(i+t) % n for t in range(length+1)]

    labels = list(product(deficits, range(n)))
    ban = {k: set() for k in labels}
    counts = [0, 0]
    for (a, i), (c, j) in product(labels, repeat=2):
        A = arc(i, s-a)
        B = arc(j, s-c)
        new = [fresh(A, 'a'), fresh(B, 'b')]
        ends = {A[0], A[-1], B[0], B[-1]}
        if (j-i) % n == a + 2*c + 1:
            union(3*s, [A, B]+new)
            counts[0] += 1
            ban[a, i].add((c, j))
            ban[c, j].add((a, i))
        length = s-a-c-1
        for x in ends:
            gap = arc(x, length)
            if gap[-1] in ends and ends.isdisjoint(gap[1:-1]):
                union(3*s, [arc(gap[-1], n-length)]+new)
                counts[1] += 1
                ban[a, i].add((c, j))
                ban[c, j].add((a, i))
    return ban, counts


def subsets(items):
    items = sorted(items)
    for n in range(len(items)+1):
        for sub in combinations(items, n):
            yield set(sub)


def rotations(s, deficits, ban):
    """If choices one and two fail, enumerate the possible periodic bad sets.

    A witnessing division starts at zero, so F_0 and F_1 are both clean.
    The types of the individual covering arcs can differ between halves.
    """
    def avoid(labels):
        return set().union(*(ban[x] for x in labels))

    def coverings(bad):
        starts = {i for i in bad if i-1 in bad} if 2 in deficits else set()
        for pairs in subsets(starts):
            single = bad - pairs - {i-1 for i in pairs}
            chosen = {(2, i) for i in pairs} | {(1, i) for i in single}
            if chosen.isdisjoint(avoid(chosen)):
                yield chosen

    active = []
    for J in subsets(range(s)):
        if all((i+1) % s not in J for i in J):
            active.append((J, {(0, j+t) for j in J for t in (0, s)}))
    tested = [0, 0, 0]
    for U in subsets(range(2, s)):
        if any(i-1 not in U and i+1 not in U for i in U):
            continue
        tested[0] += 1
        triples = [i for i in range(s) if U.isdisjoint(
            {(i-1) % s, i, (i+1) % s})]
        for L, R in product(list(coverings(U)), repeat=2):
            chosen = L | {(a, i+s) for a, i in R}
            excluded = avoid(chosen)
            if not chosen.isdisjoint(excluded):
                continue
            tested[1] += 1
            for J, labels in active:
                if labels.isdisjoint(excluded):
                    tested[2] += 1
                    assert any(i not in J and (i-1) % s not in J for i in triples)
    return tested


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    for s in (7, 9, 11, 13):
        deficits = range(2 if s < 11 else 3)
        print("s", s, "initial unions", splits(s, deficits))
        ban, totals = conflicts(s, deficits)
        print("overlap and gap witnesses", totals)
        print("bad sets, coverings, active patterns", rotations(s, deficits, ban))
    print("All checks passed.")
