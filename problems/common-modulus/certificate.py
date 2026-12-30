#!/usr/bin/env python3
"""Outward-rounded integer arithmetic for the comparison in main.tex."""
from bisect import bisect_left
from math import isqrt
import sys
from collections import defaultdict

if not __debug__:
    raise RuntimeError("verification needs Python assertions")

K = 2**15
M = 2**22
S = 2**128
GRID = sorted({i * 2**j for i in range(1, 9) for j in range(23)
               if i * 2**j <= M})


def ceil(a, b):
    return -((-a) // b)


def primes():
    table = bytearray([1]) * (M + 1)
    for p in range(2, isqrt(M)+1):
        if table[p]:
            table[p*p::p] = bytes((M-p*p)//p + 1)
    return [p for p in range(7, M+1, 2) if table[p]]


def threshold(q):
    if q > 10000:
        return (2*q + 2)//5
    starts = (7, 11, 23, 41, 71, 137, 263, 499, 967, 1861, 3607, 6991)
    return 2**sum(p <= q for p in starts)


def step(p, state, cap=threshold):
    f, a, b, c = state
    d = cap(p)
    smart = p <= 10000
    if smart:
        # f(2d-2) <= p-d+1 suffices for the convex penalty.
        x = 2*d-2
        i = bisect_left(GRID, x)
        l, r = GRID[i-1:i+1]
        assert f[l]*(r-x)+f[r]*(x-l) <= S*(p-d+1)*(r-l), p
    g = {}
    for z in GRID:
        y = 2*z
        high = f[y] if y <= M else a*y**3+b*y+c
        den = p - (min(z, d) if smart else d)
        g[z] = f[z]+ceil(high-f[z]+S*max(0,z-d), den)
    return (g, a+ceil(7*a,p-d), b+ceil(b+S,p-d), c+ceil(-d*S,p-d))


def diagonal(P):
    # Keep the two systems separate above K.
    a = ceil(S, M*M)
    state = ({z:a*z**3 for z in GRID},a,0,0)
    for p in reversed(P):
        if p <= K:
            break
        state = step(p,state)
    g, a, b, c = state
    # On the union add the two potentials supported on their own boxes.
    state = ({z:2*f for z,f in g.items()},2*a,2*b,2*c)
    for p in reversed(P):
        if p <= K:
            state = step(p,state)
    return [0]+[ceil(state[0][j]*10**6,S) for j in range(1,9)]


# Subsets of the three axes 2, 3, 5 in increasing bit-mask order.
D = (1,2,3,6,5,10,15,30)


def overlap_costs(P):
    L = 2400
    B = 2**120
    sums = [B]+[0]*L
    product = B
    for p in P:
        if p > K:
            break
        a = p-threshold(p)
        product += ceil(product*p**3, a**4)
        shift = (p**20-1).bit_length()
        # Entries with j+shift >= L go into one final state.
        sums[L] += ceil(sum(sums[L-shift:]), a)
        for j in range(L-1,shift-1,-1):
            sums[j] += ceil(sums[j-shift], a)
    print("Fourth moment product at most",ceil(product,B))
    assert product < 16000*B
    bounds = []
    for d in D:
        start = ((10**600-1)//d**20).bit_length()
        assert 0 < start <= L
        bounds.append(ceil(10**9*sum(sums[start:]),B))
    return bounds


def upper(F, bounds, row):
    N, *v = row
    assert len(v)==16 and N>0
    # h[i] is the weighted hinge at threshold i-1.
    h = [N+v[0]]+v[:8]+[0,0]
    mass = [h[j]-2*h[j+1]+h[j+2] for j in range(9)]
    assert min(mass)>=0 and sum(mass)==N
    base = ceil(sum(m*x for m,x in zip(mass,F)),N)
    scores = v[8:]
    assert all(0 < z <= N for z in scores)
    large = ceil(sum(z*b for z,b in zip(scores,bounds)),1000*N)
    fourth = sum(d**3*z**4 for d,z in zip(D,scores))
    # Ceiling in millionths for the Holder bound assuming sum(1/m) <= 10^-5.
    x = 16000 * 10**9 * fourth
    small = isqrt(isqrt((x-1)//N**4))+1
    assert ((small-1)*N)**4 < x <= (small*N)**4
    return base+large+small


def check(F,bounds,path):
    table = defaultdict(dict)
    with open(path,encoding='ascii') as rows:
        for line in rows:
            k,i,j,mode,*row=map(int,line.split())
            assert 0<=k<64 and min(i,j)>=0 and 0<=mode<6
            assert mode not in table[k,i,j]
            table[k,i,j][mode]=upper(F,bounds,row)
    assert len(table)==950
    assert {k for k,i,j in table}==set(range(64))
    assert all(len(scores)==6 for scores in table.values())
    vals={key:min(scores.values()) for key,scores in table.items()}
    print("allocation assignments maximum")
    for k in range(64):
        local=[v for (a,_,_),v in vals.items() if a==k]
        print(k,len(local),max(local))
    print("Success with constant weights",
          sum(min(scores[t] for t in range(4))<10**6 for scores in table.values()))
    print("Assignments",len(vals),"maximum in millionths",max(vals.values()))
    assert max(vals.values()) < 10**6


if __name__ == "__main__":
    ps = primes()
    print("Primes from 7 through M",len(ps))
    f = diagonal(ps)
    print("Diagonal in millionths",f)
    beta = overlap_costs(ps)
    print("Large products in billionths",beta)
    check(f,beta,sys.argv[1])
