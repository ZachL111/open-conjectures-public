"""Exact small analogues of the two attacks, using only Python's standard library."""
from fractions import Fraction as F
from itertools import combinations, product

if not __debug__:
    raise RuntimeError("Assertions must be enabled.")


def solve(a):
    """Gaussian elimination on a rational augmented matrix."""
    for i in range(len(a)):
        p = a[i][i]
        assert p
        a[i] = [x/p for x in a[i]]
        for j, row in enumerate(a):
            if j != i and row[i]:
                a[j] = [x-row[i]*y for x,y in zip(row,a[i])]
    return [row[-1] for row in a]


def hit(Q, y):
    """Mean first visits to y, starting at every vertex."""
    n = len(Q)
    A = [[F(i == j) - Q[i].get(j,0)*int(i != y) for j in range(n)]
         + [F(i != y)] for i in range(n)]
    h = solve(A)
    assert h[y] == 0
    for i in range(n):
        if i != y:
            assert h[i] == 1+sum(q*h[j] for j,q in Q[i].items())
    return h


def check(N, d, D, eps):
    r = (1+eps)/(1-eps)
    leaf = N
    n = N+1+N*d*D
    def layer(root, i):
        start = N+1+(root*D+i-1)*d
        return [root] if not i else list(range(start,start+d))
    edges = [(x,y,0) for x,y in combinations(range(N),2)] + [(0,leaf,0)]
    for x in range(N):
        for i in range(1,D+1):
            edges += [(a,b,i) for a,b in product(layer(x,i-1),layer(x,i))]
    m = len(edges)
    assert m == N*(N-1)//2 + N*(d+(D-1)*d*d)+1
    def walk(tilt=False):
        W = [{} for _ in range(n)]
        for x,y,i in edges:
            W[x][y] = W[y][x] = r**(-max(0,i-2)) if tilt else F(1)
        V = sum(sum(row.values()) for row in W)
        Q = [{y:w/sum(row.values()) for y,w in row.items()} for row in W]
        return Q,V
    def admissible(Q):
        for row in Q:
            assert sum(row.values()) == 1
            assert all(1-eps <= len(row)*q <= 1+eps for q in row.values())
    P,V = walk()
    assert V == 2*m and hit(P,leaf)[0] == 2*m-1
    Q = [row.copy() for row in P]
    for i in range(N):
        for j in range(N+1):
            if j in Q[i]:
                if j in (0,leaf):
                    Q[i][j] *= 1-eps
                else:
                    Q[i][j] *= 1+eps/(N-2+int(i == 0))
    admissible(Q)
    g = [F(1)]*n
    g[0] = (1-eps)/(1+eps/(N-1))
    for i in range(1,D+1):
        for x in layer(0,i):
            g[x] = g[0]
    g[leaf] = g[0]*(1-eps)
    mass = [a*len(row) for a,row in zip(g,Q)]
    for i,row in enumerate(Q):
        for j,q in row.items():
            assert mass[i]*q == mass[j]*Q[j][i]
    assert hit(Q,leaf)[0]+1 == sum(mass)/mass[leaf]

    Q,V = walk(True)
    admissible(Q)
    x,y = layer(1,D)[0],layer(2,D)[0]
    h,k = hit(Q,y),hit(Q,x)
    assert h[x] == k[y] and h[x] >= V*(1+r**(D-2))/d
    for i in range(1,D+1):
        z = layer(1,i)[0]
        val = hit(Q,z)[1] + hit(Q,1)[z]
        # Unit flow across the first cut, intermediate cuts and target edges.
        stop = max(i,2)
        upper = 1/F(d) + sum(r**max(0,j-2)/d**2 for j in range(2,stop))
        if i == 1:
            upper += F(1,d*d)
        upper += r**max(0,stop-2)/d
        assert val <= V*upper
    print(f'N={N}, d={d}, D={D}, epsilon={eps}, vertices={n}, edges={m}')
    print(f'  reversible attack: mean time between tips = {h[x]}')


if __name__ == '__main__':
    for args in [(3,2,3,F(1,5)),(4,2,4,F(1,4)),(3,3,4,F(1,2)),
                 (3,2,5,F(5,6))]:
        check(*args)
    print('Both admissibility tests, leaf returns, tip lower bounds and arm flows passed.')
