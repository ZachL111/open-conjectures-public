"""Exhaust the finite sign-selection problem and test the covering construction."""
from itertools import combinations, product
from collections import Counter
from math import prod

def subsets(V):
    return (frozenset(S) for k in range(len(V)+1) for S in combinations(sorted(V), k))

def graphs(n):
    V = frozenset(range(n))
    for edges in subsets(frozenset(combinations(range(n),2))):
        N = [set() for _ in V]
        for i, j in edges:
            N[i].add(j)
            N[j].add(i)
        yield V, edges, N

def choices(V):
    return (dict(zip(sorted(V), s)) for s in product((-1, 1), repeat=len(V)))

def base(V, N):
    """Vectors returned as 2d, as dictionaries indexed by V."""
    for s in choices(V):
        D = {}
        U = set(V)
        while U:
            b = min((i for i in U if U & N[i]), default=None)
            if b is None:
                D.update({i: 2*s[i] for i in U})
                break
            L = N[b] & U
            if s[b]*prod(s[j] for j in L) == 1:
                D[b] = 3*s[b]
                D.update({j: s[j] for j in L})
                U -= L
            else:
                D[b] = s[b]
            U.remove(b)
        yield D

def directions(V, N, A):
    """All vectors 2d for the independent pivot set A."""
    for H in subsets(A):
        R = V - A - set().union(*(N[i] for i in H))
        for s in choices(H):
            for D in base(R, N):
                D.update({i: 2*s[i] for i in H})
                yield tuple(D.get(i, 0) for i in sorted(V))

def sign_test(n, counts):
    """For every assignment to C, Z, W and every required sign pattern
    on C and W, test the inductive claims. A bitset stores all patterns
    witnessed by some vector. On Z we require |d_i|<=1, with sign match
    when |d_i|=1. We include either sign even at actual zero.
    """
    for V, edges, N in graphs(n):
        F = list(base(V, N))
        counts['graphs'] += 1
        for C in subsets(V):
            L = set().union(*(N[i] for i in C))
            if C & L:
                continue
            for extra in subsets(V-C-L):
                Z = extra | L
                seen = 0
                for D in F:
                    if any(abs(D[i]) < 2 for i in C) or any(abs(D[j]) > 2 for j in Z):
                        continue
                    if any(abs(D[i]) <= abs(D[j]) for i in C for j in N[i]):
                        continue
                    signmask = sum(1 << i for i in V if D[i] > 0)
                    matches = 1 << signmask
                    for j in Z:
                        if abs(D[j]) == 1:
                            matches |= (matches >> (1 << j) if D[j] > 0 else matches << (1 << j))
                    seen |= matches
                assert seen == (1 << (1 << n))-1, (n, edges, C, Z)
                counts['signed classes'] += 1 << n

def grid_test(n, counts):
    """Grid coordinates X=4x, family members D=2d. Test each grid point
    by seeking a vector meeting the proof conditions on equality indices.
    """
    for V, edges, N in graphs(n):
        grid = [X for X in product(range(-4, 5), repeat=n)
                if all(abs(X[i])+abs(X[j]) <= 4 for i, j in edges)]
        cache = {}
        def mask(D):
            if D not in cache:
                # Check all signed inequalities, including zero-coordinate ties.
                bad = [(i,j,s,t) for i,j in edges for s,t in product((-1,1), repeat=2)
                       if s*D[i]+t*D[j] <= 0]
                allowed = [set(x for x in range(-4,5) if abs(x-d)<=2) for d in D]
                bits = bytearray((len(grid)+7)//8)
                for k, X in enumerate(grid):
                    if not all(x in T for x, T in zip(X, allowed)):
                        continue
                    if not all(s*X[i]+t*X[j] < 4 for i,j,s,t in bad):
                        continue
                    # On S, all magnitudes <= 1/2 apart from isolated ones.
                    # The indices at exactly 1/2 form an independent set.
                    S = {i for i in V if abs(X[i]-D[i]) == 2}
                    if any(N[i] & S for i in S if abs(X[i]) > 2):
                        continue
                    if any(i in S and j in S and abs(X[i]) == abs(X[j]) == 2
                           for i, j in edges):
                        continue
                    bits[k//8] |= 1 << (k%8)
                cache[D] = int.from_bytes(bits, 'little')
            return cache[D]
        for A in subsets(V):
            if any(i in A and j in A for i, j in edges):
                continue
            ds = list(directions(V, N, A))
            bound = sum(1 << (n-len(A)+len(H)-len(set().union(*(N[i] for i in H))))
                        for H in subsets(A))
            assert len(ds) == bound
            seen = 0
            for D in ds:
                seen |= mask(D)
            assert seen == (1 << len(grid))-1, (edges, A)
            counts['pivot sets'] += 1
            counts['grid requests'] += len(grid)

if __name__ == '__main__':
    counts = Counter()
    for n in range(1, 6):
        sign_test(n, counts)
    print(f"Dimensions 1 to 5. Labelled graphs {counts['graphs']}. "
          f"Signed classes {counts['signed classes']}.")
    for n in range(1, 5):
        grid_test(n, counts)
    print(f"Dimensions 1 to 4. Independent pivot sets {counts['pivot sets']}. "
          f"Graph, pivot set and grid point triples {counts['grid requests']}.")
    print("All integer tests passed.")
