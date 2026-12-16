"""Certify the two-degree rule using integer intervals and exact fourth roots."""
from math import isqrt
from fractions import Fraction as F
from check import bounds, graph, spider

S = 10**50


def root(x):
    return isqrt(x*S*S)


def H(N, k):
    # Lower and upper endpoints for H_N(k) in the paper.
    scale = F(k-1, 2*k*k*S)
    v = root(k**4+16) + k*root(17)
    z = 2*N-4*k
    lower = v + z*root(2) + min(z,0)
    upper = v + 1 + k + z*root(2) + max(z,0)
    return lower*scale,upper*scale


def spider_degree(n):
    assert n >= 3
    N = n-1
    L = isqrt(isqrt(8*N*N))
    if L == 2:
        return L
    lo0,hi0 = H(N,L-1)
    lo1,hi1 = H(N,L)
    if hi0 < lo1:
        return L-1
    if hi1 < lo0:
        return L
    # For arbitrary orders, refine only the deciding radical sum.
    k = L-1
    q = 10*S
    while True:
        terms = [(k**3,(k+1)**4+16), (k*(k+1),17),
                 (-(k-1)*(k+1)**2,k**4+16),
                 (-(4*k*(k+1)+2*N*(k*k-k-1)),2)]
        u = sum(c*isqrt(x*q*q) for c,x in terms)
        if u + sum(min(c,0) for c,x in terms) > 0:
            return k
        if u + sum(max(c,0) for c,x in terms) < 0:
            return k+1
        q *= 10


def profile(k):
    a,b = H(0,k)
    c,d = H(0,k+1)
    size = F(2*k*k*(k+1)**2, k*k-k-1)
    return (c-b)*size,(d-a)*size


def check():
    assert profile(2)[1]<19
    for k in range(3,10):
        a,b = profile(k)
        assert (k+1)**2+F(k,2)<a<b<(k+2)**2-F(k,2)
    print('crossing bounds 2 through 9 passed')
    count = large = 0
    N = 2
    bestgap = 1
    while True:
        L = isqrt(isqrt(8*N*N))
        if L>=181:
            break
        if L<=10:
            n = N+1
            k = spider_degree(n)
            a,b = bounds(graph(spider(n,k)))
            for j in range(2,n):
                if j != k:
                    assert bounds(graph(spider(n,j)))[1]<a
                    count += 1
        else:
            k = L-1
            a,b = H(N,k)
            c,d = H(N,k+1)
            gap = max(a-d,c-b)
            err = F(4*(k+1),(k-1)**(2*(N//(k+1))))
            assert gap > err
            bestgap = min(bestgap, gap-err)
            large += 1
        N += 1
    print('small pair comparisons',count)
    print('rigorous separations for 11 <= L <= 180',large,'last order',N)
    print('minimum surplus exceeds',int(bestgap*10**16),'/ 10^16')
    print('degrees for n = 3 through 25',[spider_degree(i) for i in range(3,26)])


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions")
    check()
