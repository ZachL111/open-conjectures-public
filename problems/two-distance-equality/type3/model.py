"""Exact rational generation of the four-point constraints for a type-three center.

This module uses only the standard library. Every variable is a normalized
ordered, injective flag count, averaged over the two global choices of the
height sign. Each unused frame label is oriented by its own independent coin.
Index 0 is the constant 1. All horizontal inner products are scaled by 6.
"""
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import permutations, product
from math import prod

A, PLUS, MINUS, E = 0, 1, -1, 2
Y = (A, PLUS, MINUS)
T = Y + (E,)


def frame(i):
    return i in (A, E)


def norm(i):
    return 15 if frame(i) else 20


def maxedge(i, j):
    return 2 if E in (i, j) and (not frame(i) or not frame(j)) else 1


def gram(i, j, e):
    if frame(i) and frame(j):
        return 3 - 6*e
    if frame(i) or frame(j):
        return 6 - 6*e
    return 9 - 6*e - i*j


def edge(a, b):
    i, j = min(a, b), max(a, b)
    assert i < j
    return j*(j-1)//2 + i


def links(t, j):
    return product(*(range(1 + maxedge(i, j)) for i in t))


def graphs(t):
    return product(*(range(1 + maxedge(t[i], t[j]))
                     for j in range(1, len(t)) for i in range(j)))


@lru_cache(None)
def catalog():
    """All equivalent descriptions of every flag have the same index."""
    index = {}
    flags = [[] for k in range(5)]
    for k in range(5):
        for t in product(T, repeat=k):
            for edges in graphs(t):
                if (t, edges) in index:
                    continue
                v = sum(map(len, flags))
                flags[k].append((t, edges))
                for p in permutations(range(k)):
                    for flip in (1, -1):
                        s = tuple(t[i] if frame(t[i]) else flip*t[i] for i in p)
                        for o in product(*((1, -1) if i == E else (1,) for i in s)):
                            e = tuple(edges[edge(p[i], p[j])] if o[i]*o[j] == 1
                                      else maxedge(s[i], s[j]) - edges[edge(p[i], p[j])]
                                      for j in range(1, k) for i in range(j))
                            assert index.setdefault((s, e), v) == v
    assert list(map(len, flags)) == [1, 3, 12, 66, 544]
    return index, flags


def row():
    return defaultdict(int)


def square(n):
    return [[row() for j in range(n)] for i in range(n)]


def anchored_gram(t, e):
    return [[norm(a) if i == j else gram(a, b, e[edge(i, j)])
             for j, b in enumerate(t)] for i, a in enumerate(t)]


def partial(B, t, degs):
    """Sum over the 276 frame labels, with the anchored labels deleted."""
    s = [i for i, d in enumerate(degs) for _ in range(d)]
    if len(s) == 2:
        z = 180*B[s[0]][s[1]]
    else:
        i, j, k, l = s
        z = 108*(B[i][j]*B[k][l]+B[i][k]*B[j][l]+B[i][l]*B[j][k])
    for i, a in enumerate(t):
        if frame(a):
            z -= prod(B[i][j] for j in s)
    return z


def projected(B, x, y):
    """x^t B^{-1} y for a Gram matrix of size at most 2."""
    if not B:
        return 0
    if len(B) == 1:
        return Q(x[0]*y[0], B[0][0])
    (a, b), (c, d) = B
    assert a*d > b*c
    return Q(x[0]*(d*y[0]-b*y[1])+x[1]*(a*y[1]-c*y[0]), a*d-b*c)


def lifts(j, t):
    for u in links(t, j):
        yield u, tuple(gram(i, j, e) for i, e in zip(t, u))


def partitions(k):
    """Restricted-growth words for set partitions of k ordered slots."""
    if k == 1:
        yield (0,)
        return
    for a in partitions(k-1):
        for i in range(max(a)+2):
            yield a + (i,)


class System:
    def __init__(self, size, low, high, bound):
        self.size = size
        self.low = low
        self.high = high
        self.bound = Q(bound)
        self.index, self.flags = catalog()
        self.d = sum(map(len, self.flags))
        self.eq = []
        self.le = [{i:-1} for i in range(1, self.d)]
        self.psd = []
        self.extensions()
        self.anchors()
        self.pairs()

    def extensions(self):
        m = self.size
        for level in self.flags[:4]:
            for t, e in level:
                v = self.index[t, e]
                for group, count in ((Y, m), ((A, E), 276)):
                    R = row()
                    R[v] -= Q(count - sum(i in group for i in t), m)
                    for j in group:
                        for u in links(t, j):
                            R[self.index[t+(j,), e+u]] += 1
                    self.eq.append(R)
                for sign, bound in ((1, self.high), (-1, self.low)):
                    R = row()
                    R[v] -= sign*Q(bound - t.count(A), m)
                    for u in links(t, A):
                        R[self.index[t+(A,), e+u]] += sign
                    self.le.append(R)
                B = anchored_gram(t, e)
                for degs in product(*(range(2 if frame(i) else 3) for i in t)):
                    if sum(degs) not in (2, 4):
                        continue
                    R = row()
                    R[v] -= Q(partial(B, t, degs), m)
                    for j in (A, E):
                        for u, products in lifts(j, t):
                            coeff = prod(z**a for z, a in zip(products, degs))
                            R[self.index[t+(j,), e+u]] += coeff
                    self.eq.append(R)

    def anchors(self):
        for r in range(3):
            for t, e in self.flags[r]:
                B = anchored_gram(t, e)
                for degree in range(3):
                    # An omitted line and its negative give redundant rows.
                    # Retain just a principal submatrix.
                    S = []
                    for j in T:
                        for u, x in lifts(j, t):
                            if j == E:
                                w = tuple(maxedge(i,j)-h for i,h in zip(t,u))
                                if u > w or (u == w and degree == 1):
                                    continue
                            S.append((j, u, x, norm(j)-projected(B, x, x)))
                    assert all(q > 0 for j, u, x, q in S)
                    L = square(len(S))
                    for a, (i, u, x, q) in enumerate(S):
                        for b, (j, w, y, z) in enumerate(S):
                            R = L[a][b]
                            F = projected(B, x, y)
                            def kernel(c):
                                if degree == 0:
                                    return 1
                                if degree == 1:
                                    return c
                                return (23-r)*c*c - q*z
                            for h in range(1+maxedge(i,j)):
                                k = self.index[t+(i,j), e+u+w+(h,)]
                                R[k] += kernel(gram(i,j,h)-F)
                            if a == b:
                                # With replacement, repeated E means a new
                                # independent sign on the same underlying label.
                                k = self.index[t+(i,), e+u]
                                mass = (Q(1, self.size) if i != E else
                                        Q(1 + int(all(h == 0 for h in x)), 2*self.size))
                                R[k] += kernel(q)*mass
                    self.psd.append((L, ('anchor', t, e, degree)))

    def pairs(self):
        m = self.size
        cells = self.cells = [(i, j, e) for i, j in product(Y, repeat=2)
                              for e in ((-1, 0, 1) if i == j else (0, 1))]
        # Pair cells with replacement. e=-1 means a repeated vertex.
        matrices = [square(len(cells)) for _ in range(4)]
        for p in partitions(4):
            k = max(p)+1
            scale = Q(1, m**(4-k))
            for t in product(Y, repeat=k):
                s = tuple(t[h] for h in p)
                for e in graphs(t):
                    v = self.index[t, e]
                    h = tuple(-1 if p[i] == p[j] else e[edge(p[i],p[j])]
                              for j in range(1,4) for i in range(j))
                    a = cells.index((s[0], s[1], h[0]))
                    b = cells.index((s[2], s[3], h[5]))
                    w = tuple(norm(s[i]) if h[edge(i,j)] == -1
                              else gram(s[i], s[j], h[edge(i,j)])
                              for j in range(1,4) for i in range(j))
                    # w in slot order 01,02,12,03,13,23.
                    kernels = (1, w[1], 23*w[1]*w[1] - norm(s[0])*norm(s[2]),
                               23*w[1]*w[4] - w[0]*w[5])
                    for L, c in zip(matrices, kernels):
                        L[a][b][v] += c*scale
        self.psd.extend((L, ('pair', k)) for k,L in enumerate(matrices))
        for b in range(len(cells)):
            R = row()
            D = row()
            for a, (i, j, e) in enumerate(cells):
                z = norm(i) if e == -1 else gram(i, j, e)
                c = Q(z+i*j, 6) - self.bound
                d = (int(i == A)-Q(self.low,m))*(int(j == A)-Q(self.high,m))
                for v, y in matrices[0][a][b].items():
                    R[v] += c*y
                    D[v] += d*y
            self.le.extend((R,D))


CASES = [(295,151,171,Q(5022,10000)),
         (291,141,145,Q(4943,10000)), (291,146,150,Q(4943,10000)), (291,151,152,Q(4943,10000)),
         (293,137,145,Q(5007,10000)), (293,146,150,Q(5007,10000)), (293,151,165,Q(5007,10000)),
         (296,131,150,Q(507,1000)), (296,151,165,Q(507,1000)),
         (296,166,210,Q(507,1000)), (296,211,276,Q(507,1000))]

CASES += [(289,147,148,Q(487,1000)),
          (290,143,145,Q(4924,10000)),(290,146,150,Q(4924,10000)),
          (292,141,145,Q(4966,10000)),(292,146,150,Q(4966,10000)),(292,151,154,Q(4966,10000)),
          (295,138,150,Q(5022,10000))]
