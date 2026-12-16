"""Exhaust maximal independent sets of the proposed extremizers using integer sets."""


def example(n):
    p, e = divmod(n-2, 2)
    x, y, z = 0, 1, 2
    X, Y = set(range(3, 3+p)), set(range(3+p, n))
    adj = [set() for _ in range(n)]
    for v, neighbors in ((x, X | {y}), (y, Y), (z, {y} | X | set(range(3+p, 4+p+e)))):
        for w in neighbors:
            adj[v].add(w)
            adj[w].add(v)
    return adj


def sizes(adj, left, excluded, size=0):
    # Branch on including and excluding an undecided vertex. Prune when
    # a previously excluded vertex can no longer be dominated.
    if any(not (adj[u] & left) for u in excluded):
        return
    if not left:
        yield size
        return
    u = max(left, key=lambda v: len(adj[v] & left))
    rest = left - {u}
    yield from sizes(adj, rest - adj[u], excluded - adj[u], size+1)
    yield from sizes(adj, rest, excluded | {u}, size)


def check(n):
    g = example(n)
    V = set(range(n))
    seen = {0}
    while True:
        new = seen.union(*(g[v] for v in seen))
        if seen == new:
            break
        seen = new
    assert seen == V
    M = {v for v in V if len(g[v]) == max(map(len, g))}
    assert M == {2}  # hence alpha is 1
    H = V-M
    assert H <= {0,1} | g[0] | g[1]
    assert not any(H <= {v} | g[v] for v in H)  # hence gamma is 2
    answer = min(sizes(g, V, set()))
    assert answer == (n-2)//2
    return answer


if __name__ == '__main__':
    for n in range(14, 151):
        answer = check(n)
        if n in (14,15,149,150):
            print('n',n,'i',answer,'denominator 5')
    print('137 examples passed')
