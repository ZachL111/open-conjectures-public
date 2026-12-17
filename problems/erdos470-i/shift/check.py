"""Rational certificate for a shifted-prime proportion. Python 3.10+."""
from fractions import Fraction as Q
from pathlib import Path
from itertools import combinations, combinations_with_replacement as multisets
assert __debug__
rows = iter(Path(__file__).with_name('knots.txt').read_text().splitlines())
N = int(next(rows))
assert N >= 12 and N % 4 == 0
grid = range(N//4, N//2+1)
scale = 10**10
a, b, c = map(int, next(rows).split())
assert a > 0 and c > 0 and 4*a*c >= b*b
F, G, H = {}, {}, {}
for i in grid:
    F[i], G[i] = map(int, next(rows).split())
    assert min(F[i], G[i]) >= 0
for line in rows:
    i, j, h = map(int, line.split())
    assert i in grid and j in grid and i <= j and i+j+2 < N
    assert h >= 0 and (i,j) not in H
    H[i,j] = h

# Smooth-event constraints, scaled by N^2 times scale.
checked = 0
for k in range(4):
    for r in multisets(grid, k):
        u = N - sum(r)
        if u < -k:
            continue
        value = (a+sum(F[i] for i in r)+
                 sum(H.get(pair,0) for pair in combinations(r,2)))*N*N
        value += (b+sum(G[i] for i in r))*u*N + c*u*u
        assert value >= scale*N*N, (r, value)
        checked += 1
print('mesh', N, 'constraints', checked, 'pair entries', len(H))

# Add the loss from independent rounding to each adjacent endpoint.
def extra(i):
    drop = max([0]+[G[j]-G[j+1] for j in (i-1,i) if j in G and j+1 in G])
    return Q(c+N*drop, 4*N*N)
def L(x):
    # Upper bound on log(1/(1-z)), z=2x-1/2 in [0,1/2].
    z = 2*x-Q(1,2)
    assert 0 <= z <= Q(1,2)
    return sum(z**j/j for j in range(1,25)) + z**25/(25*(1-z))
def values(i):
    x = Q(i,N)
    return F[i]+extra(i), G[i], Q(1,2)-x+2*L(x), 1/x
def integrand(quad):
    f,g,m,inv = quad
    return (f+g*m)*inv
one = 0
for i in list(grid)[:-1]:
    l, r = values(i), values(i+1)
    mid = [Q(x+y,2) for x,y in zip(l,r)]
    one += (integrand(l)+4*integrand(mid)+integrand(r))/(6*N)
two = 0
for (i,j), h in H.items():
    # Half area for endpoint hats, two orientations off the diagonal.
    mult = 2**sum(x in (N//4,N//2) for x in (i,j))
    two += Q((1 if i==j else 2)*h*N, mult*max(i-1,N//4)*max(j-1,N//4)*(N-i-j-2))
poly = a + Q(b,4) + 3*Q(c,32)
total = (poly+one+two)/scale
for key, part in [('quadratic',poly),('single and mixed',one),('pairs',two)]:
    print(key, 'upper in trillionths', -((-part*10**12)//scale))
print('total upper in trillionths', -((-total*10**12)//1))
assert total < Q(4394,10000)
