"""Direct checks of both quantile inequalities using mpmath 1.3.0."""
from math import comb
from mpmath import mp as m

if not __debug__:
    raise RuntimeError("Run without -O.")

m.dps = 65
checks = 0
for N in range(2, 21):
    for n in range(1, N):
        for r in range(1, N):
            mu = m.mpf(n*r)/N
            s = m.sqrt(m.mpf(n*(N-n)*r*(N-r))/N**3)
            g = m.mpf(abs((N-2*n)*(N-2*r)))/N**2
            D = comb(N, n)
            A = 0
            L = -m.inf
            for a in range(max(0, n+r-N), min(n, r)+1):
                A += comb(r, a)*comb(N-r, n-a)
                R = m.sqrt(2)*m.erfinv(m.mpf(2*A-D)/D)
                clip = lambda x: min(R, max(L, x))
                z = abs(clip(0))
                assert abs(a-mu) < 1 + s*z + g*z*z/6
                for sign in [-1, 1]:
                    y = clip(-2*sign*s)
                    assert sign*(a-mu-s*y) < 1 + y*y/4
                L = R
                checks += 1
assert checks == 9785
print(checks, "quantile cells, both inequalities, 2 <= N <= 20")
