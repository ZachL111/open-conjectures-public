"""Independent finite checks for Minimum Wiener entropy in trees and graphs."""
from collections import deque
from functools import lru_cache
from itertools import combinations


def transmissions(n, edges):
    adj = [[] for _ in range(n)]
    for v, w in edges:
        adj[v].append(w)
        adj[w].append(v)
    result = []
    for root in range(n):
        dist = [-1] * n
        dist[root] = 0
        queue = deque([root])
        while queue:
            v = queue.popleft()
            for w in adj[v]:
                if dist[w] < 0:
                    dist[w] = dist[v] + 1
                    queue.append(w)
        if -1 in dist:
            return None
        result.append(sum(dist))
    return tuple(result)


def inspect_graphs():
    # Counts are derived by edge enumeration, with no isomorphism pruning.
    total = trees = 0
    for n in range(2, 7):
        pairs = list(combinations(range(n), 2))
        for mask in range(1 << len(pairs)):
            edges = [edge for i, edge in enumerate(pairs) if mask >> i & 1]
            t = transmissions(n, edges)
            if t is None:
                continue
            total += 1
            trees += int(len(edges) == n-1)
            # Scale z by 2n² to avoid rationals.
            z = sorted((2*n*x-sum(t) for x in t), reverse=True)
            assert min(z) >= 0 and sum(z) == n*sum(t)
            assert all(a-b <= 2*n*n for a, b in zip(z, z[1:]))
            # For y=(z-cutoff)_+, verify every ramp majorization inequality.
            for cutoff in (0, n*n, 2*n*n):
                y = [max(0, x-cutoff) for x in z]
                mass = sum(y)
                step = 2*n*n
                h = 1
                while h < n and step*h*(h+1)//2 < mass:
                    h += 1
                # r_i=(c-i*step)_+; store h times all values.
                hc = mass + step*h*(h+1)//2
                delta = 0
                for i, x in enumerate(y, 1):
                    delta += max(0, hc-i*h*step)-h*x
                    assert delta >= 0
                assert delta == 0
    assert (total, trees) == (27475, 1441), (total, trees)
    print("Connected labelled graphs, orders 2..6:", total, "including trees:", trees)
    print("Truncation and ramp checks:", 3*total)


def clique_path(n, k, j):
    m = n-k
    edges = list(combinations(range(k, n), 2))
    edges += [(i-1, i) for i in range(1, k)]
    edges += [(0, k+w) for w in range(j)]
    return transmissions(n, edges)


def formula(n, k, j):
    m = n-k
    c = m-1+k*(k+1)//2
    path = [m*i + m-j + (i-1)*i//2 + (k-i)*(k-i+1)//2
            for i in range(1, k+1)]
    return tuple(path + [c]*j + [c+k]*(m-j))


# Lower and upper integer bounds for 2^120 times the natural logarithm.
# For 1<=x<=2, put p/q=(x-1)/(x+1). Sum the first 48 terms of
# 2*atanh(p/q) rounding down. Each term costs <1 scaled unit, and
# the scaled tail costs <1 by 2*2^120*3^(-97)/(1-1/9)<1.
def small_log(p, q):
    assert 0 <= 3*p <= q
    return sum(((1 << 121)*p**d)//(q**d*d) for d in range(1, 97, 2))


LOG_TWO = small_log(1, 3)


@lru_cache(maxsize=None)
def log_interval(x):
    k = x.bit_length()-1
    a = 1 << k
    lo = k*LOG_TWO + small_log(x-a, x+a)
    return lo, lo+49*(k+1)


def entropy_interval(t):
    s = sum(t)
    lo, hi = log_interval(s)
    return (s*lo-sum(x*log_interval(x)[1] for x in t),
            s*hi-sum(x*log_interval(x)[0] for x in t), s)


def inspect_family():
    checked = 0
    for n in range(3, 19):
        for k in range(1, n):
            for j in range(1, n-k+1):
                t = formula(n, k, j)
                assert t == clique_path(n, k, j)
                if j == n-k and k >= 2:
                    assert sorted(t) == sorted(formula(n, k-1, 1))
                checked += 1
    print("Path-clique distance checks, orders 3..18:", checked)
    # Cambie and Dong, arXiv:2208.12209v3, Table 1. Small orders matter.
    n = 38
    _, upper, target = entropy_interval(formula(n, 8, 4))
    count = 0
    for k in range(1, n):
        for j in range(1, n-k+1):
            if (k, j) != (8, 4):
                lo, _, s = entropy_interval(formula(n, k, j))
                assert lo*target > upper*s
                count += 1
    print("Order 38, (8,4) strictly beats all other parameter pairs:", count)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit("Run without -O.")
    inspect_graphs()
    inspect_family()
