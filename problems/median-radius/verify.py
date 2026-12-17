"""Finite checks for the weighted-center paper. Python 3.9+, standard library only."""
from collections import deque
from itertools import product, combinations
from math import isqrt


def require(ok, details):
    if not ok:
        raise AssertionError(details)


def bound(d):
    if d <= 1:
        return 1
    return isqrt(d ** (d + 2) // (4 ** (d - 2)))


def vectors(total, d, least=0):
    """Nondecreasing nonnegative vectors."""
    if d == 1:
        if total >= least:
            yield (total,)
        return
    for first in range(least, total // d + 1):
        for rest in vectors(total - first, d - 1, first):
            yield (first,) + rest


def signature(n):
    # One row of each antipodal pair suffices.
    return tuple(sum(a * b for a, b in zip(n, (1,) + tail))
                 for tail in product((-1, 1), repeat=len(n) - 1))


def pattern(sig):
    return tuple((a > 0) - (a < 0) for a in sig)


def at_most(x, y):
    return all(a <= b for a, b in zip(x, y))


def exhaustive(d):
    """Enumerate all compressed instances up to the theorem's upper bound.

    A feasible s may be sorted to match n. An inversion among two coordinates
    can be exchanged. Each row value then moves toward the value of the row
    with those two signs interchanged. Both new values lie in the allowed
    intervals, by comparing the corresponding ordered pair of row values
    for n. The paper supplies the complete argument.
    """
    buckets = {}
    count = 0
    best = 0
    witness = None
    for total in range(1, bound(d) + 1):
        for n in vectors(total, d):
            count += 1
            sig = signature(n)
            bucket = buckets.setdefault(pattern(sig), [])
            # Smaller representatives of the same sign pattern suffice.
            for s, abs_sig in bucket:
                if at_most(s, n) and at_most(abs_sig, tuple(map(abs, sig))):
                    break
            else:
                bucket.append((n, tuple(map(abs, sig))))
                best, witness = total, n
    return count, best, witness


def all_points(n):
    return product(*(range(x + 1) for x in n))


def direct_maximum(d):
    """Cross-check with unsorted choices, all sign rows, no buckets."""
    rows = tuple(product((-1, 1), repeat=d))

    def dot(r, x):
        return sum(a*b for a, b in zip(r, x))

    best = 0
    for total in range(1, bound(d) + 1):
        for n in vectors(total, d):
            limits = [max(-1, dot(r, n)) for r in rows]
            distances = [sum(s) for s in all_points(n)
                         if all(dot(r, s) <= b for r, b in zip(rows, limits))]
            best = max(best, min(distances))
    return best


def grid_check(n):
    """Compare graph distances from a corner with the algebraic sign test."""
    N = sum(n)
    corners = list(product(*[(0, a) for a in n]))
    points = list(all_points(n))
    def d(x, y):
        return sum(abs(a - b) for a, b in zip(x, y))
    cnt = 0
    for x in points:
        sig = all(a <= max(-1, b) and -a <= max(-1, -b)
                  for a, b in zip(signature(x), signature(n)))
        tests = [all(d(x, a) <= max(sum(a) - 1, N - sum(a)) for a in collection)
                 for collection in (corners, points)]
        require(sig == tests[0] == tests[1], (n, x, sig, tests))
        cnt += 1
    return cnt


def check_graph(n, expected):
    """Build the unweighted graph and compute eccentricities by BFS."""
    vertices = list(all_points(n))
    ids = {x: i for i, x in enumerate(vertices)}
    adj = [[] for _ in vertices]
    def link(a, b):
        adj[a].append(b)
        adj[b].append(a)
    for x in vertices:
        for j, t in enumerate(x):
            if t > 0:
                link(ids[x], ids[x[:j] + (t - 1,) + x[j+1:]])
    N = sum(n)
    for a in product(*[(0, t) for t in n]):
        i = ids[a]
        for _ in range(N+1 - max(sum(a), N - sum(a) + 1)):
            j = len(adj)
            adj.append([])
            link(i, j)
            i = j

    def distances(root):
        dist = [-1] * len(adj)
        dist[root] = 0
        todo = deque([root])
        while todo:
            a = todo.popleft()
            for b in adj[a]:
                if dist[b] == -1:
                    dist[b] = dist[a] + 1
                    todo.append(b)
        require(min(dist) == 0, "graph disconnected")
        return dist

    origin = distances(0)
    require(max(origin) == N + 1, n)
    better = [i for i in range(len(adj)) if max(distances(i)) < max(origin)]
    first = min(origin[i] for i in better)
    require(first == expected, (n, first))
    return len(adj), first


def check_posets():
    """All posets consistent with the natural order up to six points.

    Test the middle-rank reduction and the downshift inequality. Encode
    sets by bit masks, including every pair of ideals in the check.
    """
    npos = pairs = 0
    for k in range(1, 7):
        bits = [1 << i for i in range(k)]
        below = {a: bin(a).count("1") for a in range(1 << k)}
        edges = list(combinations(bits, 2))
        for mask in range(1 << len(edges)):
            rel = {pair for i, pair in enumerate(edges) if mask & (1 << i)}
            if any((a, d) not in rel for a, b in rel for c, d in rel if b == c):
                continue
            npos += 1
            ideals = [v for v in below if not any(v & b and not (v & a) for a, b in rel)]
            mid = [a for a in ideals if below[a] in (k//2, k//2 + 1)]
            for x in below:
                def passes(A):
                    return below[x ^ A] <= max(below[A] - 1, k - below[A])
                require(all(map(passes, ideals)) == all(map(passes, mid)), (k, rel, x))
                y = x
                while True:
                    swap = next(((a, b) for a, b in rel if y & b and not (y & a)), None)
                    if swap is None:
                        break
                    y ^= swap[0] | swap[1]
                require(y in ideals and below[y] == below[x], (k, rel, x))
                require(all(below[y ^ a] <= below[x ^ a] for a in ideals), (k, rel, x))
                pairs += 1
    return npos, pairs


if __name__ == "__main__":
    print("Posets and subsets checked:", *check_posets())
    checked = 0
    for d in range(1, 5):
        for N in range(d, 11):
            for n in vectors(N, d, 1):
                checked += grid_check(n)
    print("Box points checked against all sites and corners:", checked)
    print("d  bound  sorted inputs  maximum  witness  vertices  BFS distance")
    for d in range(1, 6):
        count, distance, n = exhaustive(d)
        require(n[0] > 0, n)
        if d <= 4:
            require(distance == direct_maximum(d), (d, distance))
        require(distance == (1, 2, 4, 8, 16)[d - 1], (d, distance))
        size, bfs = check_graph(n, distance)
        print(d, bound(d), count, distance, n, size, bfs, sep="  ")
