"""Exact probability thresholds and independent matroid checks. Python >= 3.10."""
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, combinations_with_replacement, product
from math import comb

S = 10**6


@cache
def lower(k, r, a=0):
    if k == 2:
        assert a == 0
        return 2*S // (2+r)
    h, c = divmod(2*r+a, k)
    numerator = (k-c)*lower(k-1, r-h)
    if c:
        numerator += c*lower(k-1, r-h-1)
    return numerator // (k+r)


def failure(k, r, p):
    x = 1-p
    return comb(k+r, k)*x**(2**r-1)*(1+(2**(k-1)-1)*x)


def tables():
    for r, cap in ((6, 190), (7, 770), (8, 130), (9, 5)):
        for k in range(4, r if r > 6 else 5):
            z = lower(k, r)
            assert failure(k, r, Q(z, S)) < Q(cap, 1000)
            print(f"k={k} r={r} a=0  numerator={z:6}  U < {cap}/1000")
    for k, r, caps in [(5, 6, (174, 96)), (4, 5, (198, 111, 62, 25))]:
        for a, cap in enumerate(caps):
            z = lower(k, r, a)
            assert failure(k, r, Q(z, S)) < Q(cap, 100)
            print(f"k={k} r={r} a={a}  numerator={z:6}  U < {cap}/100")
    assert Q(2, 3)**10 > Q(17341, S)
    assert failure(9, 10, Q(17341, S)) < 1
    assert (1-Q(1, 2**11))*Q(4, 3)**11 > Q(21, 10)*11
    assert failure(4, 5, Q(184, 1000)) < Q(5, 3)
    assert Q(198, 100)-Q(5, 3) < Q(10, 30)
    for m in range(5):
        cap = Q((25, 25, 25, 62, 111)[m], 100)
        assert cap+Q(20-2*m, 30) < 1+Q(2*m, 15)
    print("Tail, exchange and payment inequalities passed.")


def bits(x):
    while x:
        y = x & -x
        yield y
        x -= y


def subs(x):
    y = x
    while y:
        yield y
        y = (y-1) & x
    yield 0


def subsets(n, k):
    return [sum(1 << i for i in s) for s in combinations(range(n), k)]


@cache
def probability(B, C):
    """Exact probability by conditioning on the maximum, without Jensen."""
    if not C:
        return Q(1)
    return sum(probability(B ^ v, tuple(c for c in C if not c & v))
               for v in bits(B)) / (B.bit_count()+len(C))


def multigraphs():
    total = exceptional = 0
    for C in combinations_with_replacement(subsets(4, 2), 5):
        total += 1
        p = probability(15, C)
        assert p >= Q(8, 45)
        if all(len({c for c in C if c & v}) >= 2 for v in bits(15)):
            exceptional += 1
        else:
            assert p >= Q(184, 1000)
    print(f"Five-edge multigraphs: {total}, exceptional: {exceptional}.")


def matroids(d):
    """Every labelled loopless matroid by the basis exchange axiom."""
    V = (1 << d)-1
    for k in range(1, d+1):
        candidates = subsets(d, k)
        for fam in range(1, 1 << len(candidates)):
            bases = {candidates[i] for i in range(len(candidates)) if fam >> i & 1}
            if not all(any(B & v for B in bases) for v in bits(V)):
                continue
            if all(any(B ^ i ^ j in bases for j in bits(C & ~B))
                   for B in bases for C in bases for i in bits(B & ~C)):
                yield bases


def dense_check(d, bases):
    """Check all minimal positive-rank dense sets, signed restrictions and tight sets."""
    V = (1 << d)-1
    rho = [max((B & A).bit_count() for B in bases) for A in range(V+1)]
    q = [A.bit_count()+rho[V ^ A]-rho[V] for A in range(V+1)]
    dense = {X for X in range(1, V+1) if X.bit_count() >= 2*q[X]}
    blocks = choices = 0
    for X in sorted(dense):
        if q[X] == 0 or any(Y in dense for Y in subs(X) if Y != X):
            continue
        assert X.bit_count() == 2*q[X]
        blocks += 1
        for B in bases:
            D = V ^ B
            W = {X & A for A in range(1, V+1)
                 if X & A and (B & A).bit_count() == rho[A]}
            for i in bits(X):
                for sigma in subs(X & B):
                    s = sigma
                    if (D & X) and s.bit_count() % 2 != bool(i & D):
                        s |= next(bits(D & X))
                    assert s & B == sigma
                    for chosen in [s, X ^ s]:
                        delta = (-1) ** chosen.bit_count()
                        for T in W:
                            margin = 2*((T & B).bit_count()-(T & D).bit_count())
                            margin += delta*(bool(i & T & B)-bool(i & T & D))
                            assert margin > 0
                    choices += 1
    return blocks, choices


def graphic(vertices, extra):
    """A star, with the listed edges among its leaves."""
    edges = [(0, j) for j in range(1, vertices)] + list(extra)
    bases = set()
    for B in subsets(len(edges), vertices-1):
        roots = list(range(vertices))
        for e in bits(B):
            i, j = edges[e.bit_length()-1]
            u, v = roots[i], roots[j]
            if u == v:
                break
            roots = [u if x == v else x for x in roots]
        else:
            bases.add(B)
    return len(edges), bases


def count_exchanges(d, bases):
    V = (1 << d)-1
    k = next(iter(bases)).bit_count()
    r = d-k
    C = {B: {j: sum(v for v in bits(B) if B ^ v ^ j in bases)
             for j in bits(V ^ B)} for B in bases}
    m = {B: sum(c.bit_count() == 2 for c in C[B].values()) for B in bases}
    amount = sum(1+Q((k-2)*m[B], 3*r) for B in bases)
    assert amount <= comb(d, k)
    total = Q(0)
    exc = 0
    for B in bases:
        c = tuple(sorted(C[B].values()))
        assert min(x.bit_count() for x in c) >= 2
        p = probability(B, c)
        assert S*p >= lower(k, r, r-m[B])
        total += failure(k, r, p)
        if k == 4 and m[B] == 5 and all(
                len({x for x in c if x & v}) >= 2 for v in bits(B)):
            exc += 1
            neighbors = {B ^ v ^ j for j in C[B] for v in bits(C[B][j])}
            assert len(neighbors) == 10
            assert all(m[A] <= 4 for A in neighbors)
    assert total < comb(d, k)
    if k == 4:
        assert exc > 0
    print(f"Graphic example d={d}, k={k}: {len(bases)} bases, "
          f"{exc} rank-four exceptions, expected failures < 1.")


def partitions(V):
    if not V:
        yield ()
        return
    i = V & -V
    for X in subs(V ^ i):
        for rest in partitions(V ^ i ^ X):
            yield (X | i,) + rest


@cache
def trees(V):
    if V.bit_count() == 1:
        return [(V, ())]
    return [(V, ch) for groups in partitions(V) if len(groups) > 1
            for ch in product(*(trees(Y) for Y in groups))]


def tops(node, s):
    V, children = node
    if not children:
        return {V: V}
    t = [bool(s & (X & -X)) for X, _ in children]
    t.append(not t[0])
    i = next(j for j in range(len(children)) if t[j] != t[j+1])
    choices = {X: v for child in children for X, v in tops(child, s).items()}
    choices[V] = choices[children[i][0]]
    return choices


def laminar():
    V = 31
    total = 0
    for root in trees(V):
        selectors = [tops(root, s) for s in range(V+1)]
        assert selectors == selectors[::-1]
        for F in range(1, V+1):
            covered = {s & F for s, h in enumerate(selectors)
                       if all(not X & F or v & F for X, v in h.items())}
            assert covered == set(subs(F))
            total += len(covered)
    print(f"Laminar trees on five labelled leaves: {len(trees(V))}, "
          f"{total} signed supports checked.")


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    tables()
    multigraphs()
    for d in range(1, 6):
        n = b = c = 0
        for bases in matroids(d):
            blocks, choices = dense_check(d, bases)
            n += 1
            b += blocks
            c += choices
        print(f"d={d}: {n} loopless matroids, {b} minimal positive-rank blocks, "
              f"{c} signed checks.")
    count_exchanges(*graphic(5, list(combinations(range(1, 5), 2))[:5]))
    count_exchanges(*graphic(6, [(1,2), (2,3), (3,4), (4,5), (5,1), (1,3)]))
    laminar()
    print("All checks passed.")


if __name__ == "__main__":
    main()
