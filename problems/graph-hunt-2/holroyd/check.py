"""Rational and numerical checks for the hitting-window formulas.

Python 3.9 or newer. The printed examples of limiting ratios use floats.
The determinant, pairing, phase, radial and derivative checks use integers
and rational arithmetic.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, permutations
from math import comb, exp, lgamma, log, log1p, pi, sqrt


def phase():
    values = [F(i, 16) for i in range(16)] + [1-F(1,10**i) for i in (2,4,8)]
    cosines = [F(i, 8) for i in range(-8, 9)] + [1-F(1,10**i) for i in (3,7,12)]
    checked = 0
    for c in cosines:
        D = {a: 1-2*a*c+a*a for a in values}
        v = {a: a/D[a] for a in values}
        f = {a: a*(c-a)/D[a] for a in values}
        for b,a in combinations(values, 2):
            df, dv = f[a]-f[b], v[a]-v[b]
            assert 0 < dv and df**2 <= dv
            assert df*D[a]*D[b] == (a-b)*((1+a*b)*c-a-b)
            assert dv*D[a]*D[b] == (a-b)*(1-a*b)
            for eps in [F(1,2),F(1,10),F(1,10**5),F(1,10**10)]:
                r = 1-eps
                u = r*a/(1-r*a)-r*b/(1-r*b)
                j = r*a/(1-r*a)**2-r*b/(1-r*b)**2
                assert u**2 <= j and df <= u+3*eps*dv
                checked += 1
    print("phase and radial tests",checked)


def waiting():
    count = 0
    for m in range(1,10):
        for a in range(m+1,m+17):
            for b in range(a,a+7):
                for p in [F(1,6), F(1,3), F(5,9), F(7,8)]:
                    def mass(s):
                        return comb(s-1,m-1)*p**m*(1-p)**(s-m)
                    deriv = sum(mass(s)*(m/p-(s-m)/(1-p)) for s in range(a,b+1))
                    direct = m*p**(m-1)*(comb(b,m)*(1-p)**(b-m)
                                        -comb(a-1,m)*(1-p)**(a-1-m))
                    assert deriv == direct
                    assert deriv*p == b*mass(b)-(a-1)*mass(a-1)
                    count += 1
    print("window derivative identities",count)


def matrices(n):
    # Enumerate all connected labeled graphs, then also add state-dependent
    # holding probabilities by placing loops of weight one or two.
    pairs = list(combinations(range(n),2))
    for mask in range(1<<len(pairs)):
        g = [set() for _ in range(n)]
        for k,(i,j) in enumerate(pairs):
            if mask >> k & 1:
                g[i].add(j)
                g[j].add(i)
        seen = {0}
        for _ in g:
            seen |= set().union(*(g[i] for i in seen))
        if len(seen)<n:
            continue
        for lazy in (0,1):
            w = [[lazy*(1+i%2) if i==j else int(j in g[i]) for j in range(n)]
                 for i in range(n)]
            yield [[F(v,sum(row)) for v in row] for row in w]


def check_matrix(P):
    n = len(P)
    m = n-1
    nodes = tuple(range(m))
    deg = 16

    @lru_cache(None)
    def det(vertices):
        # Coefficients of det(I-z Q restricted to vertices), by permutations.
        a = [F(0)]*(len(vertices)+1)
        for perm in permutations(vertices):
            inv = sum(i>j for i,j in combinations(perm,2))
            c = [F((-1)**inv)]
            for i,j in zip(vertices,perm):
                if P[i][j]==0 and i!=j:
                    break
                c = [(i==j)*v-P[i][j]*u for u,v in zip([0]+c,c+[0])]
            else:
                a = [u+v for u,v in zip(a,c)]
        return a

    d = det(nodes)
    Q = [row[:m] for row in P[:m]]
    Z = [[sum(Q[i][l]*Q[l][j] for l in nodes) for j in nodes] for i in nodes]
    for start in nodes:
        def cdf(R,steps):
            w = [F(i==start) for i in nodes]
            res = [F(0)]
            for _ in range(steps):
                w = [sum(w[i]*R[i][j] for i in nodes) for j in nodes]
                res.append(1-sum(w))
            return res
        hit = cdf(Q,deg)
        assert cdf(Z,deg//2)==hit[::2]
        mass = [F(0)]+[v-u for u,v in zip(hit,hit[1:])]
        lhs = [sum(d[k]*mass[s-k] for k in range(min(s,m)+1))
               for s in range(deg+1)]
        rhs = [F(0)]*(deg+1)
        def visit(path,wt):
            x = path[-1]
            if P[x][m]:
                for j,c in enumerate(det(tuple(i for i in nodes if i not in path))):
                    rhs[len(path)+j] += wt * P[x][m]*c
            for y in nodes:
                if y not in path and P[x][y]:
                    visit(path+[y],wt*P[x][y])
        visit([start],F(1))
        assert lhs==rhs
    return m


def example(n):
    # For the chosen width the common parameter centers the window.
    t = n*n
    def prob(j,s,p):
        return exp(lgamma(s)-lgamma(j)-lgamma(s-j+1)
                   +j*log(p)+(s-j)*log1p(-p))
    j = (n-1)//2
    point = prob(j,t//2,j/(t//2))
    p = (n-1)/(t+n/2)
    interval = sum(prob(n-1,s,p) for s in range(t,t+n+1))
    print(n, "%.4f"%(point*t/sqrt(n/pi)), "%.4f"%(interval*t/n/sqrt(n/(2*pi))))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    phase()
    waiting()
    for n in range(2,6):
        count = sum(check_matrix(P) for P in matrices(n))
        print("order",n,"determinant and paired CDF cases",count)
    print("n, paired point ratio and centered interval ratio to limits (numerical)")
    for n in (16,32,64,128,256,512):
        example(n)
