"""Separate exact replay of the shifted-prime certificate.

Give the path to the knots file as the sole argument. The checks use
ordered tuples, a logarithm series in (r-1)/(r+1), direct polynomial
integration, and rectangular cells for the upper bound on pairs.
"""
from fractions import Fraction
from itertools import product
from pathlib import Path
from sys import argv

if not __debug__:
    raise RuntimeError("Use Python with assertions enabled.")

Q = Fraction
items = list(map(int, Path(argv[1]).read_text().split()))
n, a, b, c = items[:4]
assert n == 480 and 4 * a * c >= b**2 and c > 0
M = 10**10
lo, hi = n // 4, n // 2
idx = range(lo, hi + 1)
p = 4 + len(idx) * 2
f = dict(zip(idx, items[4:p:2], strict=True))
g = dict(zip(idx, items[5:p:2], strict=True))
assert min(f.values()) >= 0 and min(g.values()) >= 0
H = [[0] * (hi + 1) for i in range(hi + 1)]
seen = set()
for k in range(p, len(items), 3):
    i,j,t = items[k:k+3]
    assert lo <= i <= j <= hi and i+j+2 < n and t >= 0
    assert (i,j) not in seen
    seen.add((i,j))
    H[i][j] = H[j][i] = t
nchecks = 0
mingap = None
for m in range(4):
    for r in product(idx, repeat=m):
        z = n - sum(r)
        if z < -m:
            continue
        diff = c*z*z + b*n*z + (a-M)*n*n
        for i,j in enumerate(r):
            diff += n*(n*f[j]+z*g[j])
            for k in r[:i]:
                diff += n*n*H[k][j]
        assert diff >= 0
        nchecks += 1
        if mingap is None or diff < mingap:
            mingap = diff
print('ordered inequalities', nchecks, 'minimum scaled slack', mingap)

def polyprod(a, b):
    z = [0] * (len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            z[i+j] += x*y
    return z

def vector(i):
    r = Q(2*n,3*n-4*i)
    z = (r-1)/(r+1)
    assert 0 <= z <= Q(1,3)
    log_hi = 2 * sum(z**d / d for d in range(1,20,2)) + 2*z**21/(21*(1-z*z))
    rise = max(0,g[i]-g.get(i+1,g[i]),g.get(i-1,g[i])-g[i])
    return f[i]+Q(c,4*n*n)+Q(rise,4*n), g[i], Q(1,2)-Q(i,n)+2*log_hi, Q(n,i)

single = pair = 0
for i in range(lo, hi):
    F,G,A,X = [(u,v-u) for u,v in zip(vector(i),vector(i+1))]
    terms = polyprod(G,A)
    for k,z in enumerate(F):
        terms[k] += z
    single += sum(Q(z,n*(k+1)) for k,z in enumerate(polyprod(terms,X)))
    for j in range(lo, hi):
        t = sum(H[u][v] for u in [i,i+1] for v in [j,j+1])
        if t:
            assert i+j+2 < n
            pair += Q(n*t,4*i*j*(n-i-j-2))
total = (a+Q(b,4)+Q(3*c,32)+single+pair)/M
assert total < Q(4394,10000)
for label,x in [('single and mixed',single/M),('pair cell bound',pair/M),('total',total)]:
    print(label, 'upper in trillionths', -int(-x*10**12//1))
