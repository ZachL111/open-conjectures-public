"""Small-graph determinant check for the 24-octad case.

For C=2I-A store (det C, coefficient of t in det(C+tJ)). The
determinant is affine in t by multilinearity. For a disjoint union of
components the two-term polynomials multiply modulo t^2.
"""
from itertools import combinations


def det(B):
    n = len(B)
    D = [row[:] for row in B]
    sign = previous = 1
    for i in range(n-1):
        if D[i][i] == 0:
            j = next((j for j in range(i+1,n) if D[j][i]), None)
            if j is None:
                return 0
            D[i], D[j] = D[j], D[i]
            sign = -sign
        pivot = D[i][i]
        for s in range(i+1,n):
            for t in range(i+1,n):
                z = D[s][t]*pivot - D[i][t]*D[s][i]
                assert z % previous == 0
                D[s][t] = z//previous
        previous = pivot
    return sign*D[-1][-1]


def connected(n, edges):
    visited = [False]*n
    visited[0] = True
    for _ in range(n-1):
        changed = False
        for i,j in edges:
            if visited[i] != visited[j]:
                visited[i] = visited[j] = changed = True
        if not changed:
            break
    return all(visited)


def signatures():
    out = set()
    count = 0
    for n in range(2,8):
        pairs = list(combinations(range(n), 2))
        for m in range(n-1,7):
            for edges in combinations(pairs, m):
                if not connected(n, edges):
                    continue
                C = [[2*int(i==j) for j in range(n)] for i in range(n)]
                for i,j in edges:
                    C[i][j] = C[j][i] = -1
                d = det(C)
                b = det([[x+1 for x in row] for row in C])-d
                tag = 'T' if n==3 and m==3 else ''
                if n==5 and m==6 and any(
                    all((u in p) != (v in p) for u,v in edges) for p in pairs):
                    tag = 'K'
                out.add((m,n,d,b,tag))
                count += 1
    print('Connected labelled graphs and distinct signatures', count, len(out))
    return sorted(out)


def check():
    items = signatures()
    hits = []

    def visit(start, spare, isolated, p, q, tags):
        # The isolates contribute (2+t)^isolated modulo t^2.
        if (3+isolated)*p + 2*q == 0:
            hits.append(tags)
        for j in range(start, len(items)):
            m,n,d,b,tag = items[j]
            if m > spare:
                break
            visit(j, spare-m, isolated-n, p*d, p*b + q*d, tags+(tag,))

    visit(0,6,24,1,0,())
    assert sorted(hits)==[('K',), ('T','T')]
    print('Singular graphs', hits)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Use Python with assertions enabled.')
    check()
