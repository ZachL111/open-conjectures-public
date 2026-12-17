"""Finite tests for Three consecutive degrees in edge reconstruction.
Python 3.10+ with only the standard library. These are sanity checks.
"""
from collections import Counter
from itertools import combinations, product


def powerset(items):
    for k in range(len(items)+1):
        for t in combinations(items, k):
            yield frozenset(t)


def degrees(n, edges):
    d = [0]*n
    for u, v in edges:
        d[u] += 1
        d[v] += 1
    return tuple(d)


def components(vertices, edges):
    unseen = set(vertices)
    out = []
    while unseen:
        comp = {unseen.pop()}
        while True:
            extended = comp | {x for e in edges if comp.intersection(e) for x in e}
            if extended == comp:
                break
            comp = extended
        out.append(frozenset(comp))
        unseen -= comp
    return out


def as_edge(x, y):
    return (x, y) if x < y else (y, x)


def connected(n, edges):
    return len(components(range(n), edges)) == 1


def counts(edges, d):
    return Counter(as_edge(d[x], d[y]) for x, y in edges)


def component_profile(comps, k):
    # Deliberately weaker than requiring isomorphism of the two graphs.
    return Counter(tuple(sorted(k[i] for i in c)) for c in comps)


def check_moves(n):
    """All degree-sorted representatives, including at least one per type."""
    pairs = frozenset(combinations(range(n), 2))
    tested = alternatives = moved = internal = base = 0
    for edges in powerset(pairs):
        if len(edges) < 4:
            continue
        d = degrees(n, edges)
        if d != tuple(sorted(d)) or not d[0] or not connected(n, edges):
            continue
        S = set(d)
        low = [x for x in S if x-1 not in S]
        hist = counts(edges, d)
        # A necessary condition on one card of a hypothetical pair.
        exchanges = []
        for e in edges:
            card = edges-{e}
            dc = degrees(n, card)
            for f in pairs-edges:
                if as_edge(*(dc[t]+1 for t in f)) != as_edge(*(d[t] for t in e)):
                    continue
                other = card | {f}
                dd = degrees(n, other)
                if counts(other, dd) == hist:
                    exchanges.append((e, f, other, dd))
        for I in powerset(low):
            if not I:
                continue
            tested += 1
            h = 1+max([0]+[a+1 for a in I if a+1 in S])
            A = {i for i in range(n) if d[i] in I}
            K = set(range(n))-A
            inside = frozenset(g for g in edges if set(g) <= K)
            k = degrees(n, inside)
            s = tuple(d[i]-k[i] for i in range(n))
            comps = components(K, inside)
            profile = component_profile(comps, k)
            for e, f, other, dd in exchanges:
                alternatives += 1
                X = A.intersection(e)
                assert len(X) < 2
                if X:
                    x, = X
                    y, = set(e)-X
                    if d[y] < h:
                        continue
                    moved += 1
                    assert x in f
                    z, = set(f)-X
                    assert z in K and d[z] == d[y]-1
                    assert A == {i for i in range(n) if dd[i] in I}
                    assert k[z] == k[y] and s[z] == s[y]-1
                    continue
                C = next(c for c in comps if set(e) <= c)
                if min(k[i] for i in C) < h:
                    continue
                assert not A.intersection(f)
                assert A == {i for i in range(n) if dd[i] in I}
                if any(tuple(sorted(degrees(n, inside-{e})[i] for i in piece))
                       in profile for piece in components(C, inside-{e})):
                    continue
                kk = degrees(n, inside-{e} | {f})
                cc = components(K, inside-{e} | {f})
                if (component_profile(cc, kk) != profile or
                        Counter((k[i], s[i]) for i in K) !=
                        Counter((kk[i], s[i]) for i in K)):
                    continue
                internal += 1
                assert set(f) <= C and C in cc
                D = {k[i] for i in C}
                if any(r-1 in D and r-2 in D for r in D):
                    continue
                for b, u in (e, e[::-1]):
                    if k[b]-1 in D:
                        continue
                    base += 1
                    assert b in f
                    z, = set(f)-{b}
                    assert k[z] == k[u]-1 and k[z]-1 not in D
                    assert s[z] == s[u] and kk[u] == k[z]
    print(f"n={n}: {tested} selections, {alternatives} exchanges,"
          f" {moved} attachment moves, {internal} internal moves, {base} base moves.")
    return moved, base


def closed_system(n):
    """Try to build a system satisfying only the two path move rules.
    All connected labeled graphs, with arbitrary counts in {0,1,2}.
    We relax degree-preserving isomorphism to matching degree lists.
    """
    required = {}
    for E in powerset(list(combinations(range(n), 2))):
        if not connected(n, E):
            continue
        d = degrees(n, E)
        if any(r-2 in d and r-1 in d for r in d):
            continue
        B = {i for i in range(n) if d[i]-1 not in d}
        if any(x in B and y in B for x, y in E):
            continue
        for s in product(range(3), repeat=n):
            if not sum(s):
                continue
            options = []
            for u in range(n):
                if s[u]:
                    options.append({(E, tuple(t+(i == z)-(i == u) for i, t in enumerate(s)))
                                    for z in range(n) if d[z] == d[u] and s[z] == s[u]-1})
            for b in B:
                for e in E:
                    if b not in e:
                        continue
                    u, = set(e)-{b}
                    options.append({(E-{e} | {as_edge(b,z)}, s) for z in B if
                                    z != b and d[z] == d[u]-1 and s[z] == s[u]})
            required[E, s] = options
    live = set(required)
    sizes = []
    while live:
        sizes.append(len(live))
        live = {state for state in live if all(live.intersection(opts)
                                               for opts in required[state])}
        assert len(live) < sizes[-1], "nonempty closed system"
    print(f"n={n}: remaining states under successive elimination {sizes+[0]}.")


def example(t):
    E = {e for i in range(t) for e in combinations(range(4*i, 4*i+4), 2)}
    E |= {as_edge(i, (i+4)%(4*t)) for i in range(4*t)}
    E.remove((0, 4))
    assert connected(4*t, E) and set(degrees(4*t, E)) == {4,5}
    E |= {(9, 4*t), (17, 4*t)}
    assert set(degrees(4*t+1, E)) == {2,4,5,6}


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    results = [check_moves(n) for n in range(4, 8)]
    assert all(sum(column) for column in zip(*results))
    for n in range(2, 6):
        closed_system(n)
    for t in range(6, 41):
        example(t)
    print("Example family checked for 6 <= t <= 40.")
