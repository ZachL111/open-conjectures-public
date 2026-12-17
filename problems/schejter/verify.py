"""Finite checks for the three generating circles. Python 3.10 or newer."""
from itertools import permutations
from fractions import Fraction as F
from math import factorial
from collections import Counter

def cycles(T):
    remaining = set(T)
    lengths = []
    while remaining:
        i = min(remaining)
        n = 0
        while i in remaining:
            remaining.remove(i)
            i = T[i]
            n += 1
        lengths.append(n)
    return sorted(lengths)

def step(T, i, k):
    for _ in range(k):
        i = T[i]
    return i

def five():
    counts = Counter()
    for p in permutations([3, 5, 7, 9]):
        for r in [4, 3]:
            if min(p[:r]) != p[0]:
                continue
            parts = [(0, 2, 4), (1, 6, 8), p[:r]]
            if r == 3:
                parts.append(p[3:])
            P = {i: part[(k+1) % len(part)]
                 for part in parts for k, i in enumerate(part)}
            T = {i:P[i ^ 1] for i in range(10)}
            lens = cycles(T)
            if sum(1 + n//6 for n in lens) > 2:
                counts['winding'] += 1
            else:
                assert lens == [10]
                assert any(step(T, i, 4) == (i ^ 1) for i in range(10))
                counts['paired gap'] += 1
    assert counts == {'winding': 10, 'paired gap': 4}
    print("Five directions. 14 permutations excluded, 10 by winding and 4 by paired gaps.")

# (first circle, second circle, center index modulo 168,
#  small nominal length in 84ths of a turn, disc index modulo 28)
rows = [
    (0,1,25,25,0), (1,0,163,25,1), (0,1,127,19,24),
    (1,2,40,22,6), (2,1,10,22,7), (2,1,76,22,13),
    (1,2,46,22,19), (1,0,91,25,16), (0,1,61,25,17),
    (0,2,103,19,22), (2,0,19,25,9), (0,2,151,19,26),
    (2,0,127,25,4), (2,0,67,25,11),
]
loss = {19:7, 22:3, 25:1}  # fifths of a center index

def radius():
    # Machin's identity, bounding each arctangent by successive partial sums.
    def atan(n, m):
        return sum(F((-1)**k, (2*k+1)*n**(2*k+1)) for k in range(m))
    upper = 16*atan(5,7) - 4*atan(239,2)
    assert upper < F(314160,100000)
    root = F(1733,1000)
    assert root**2 > 3
    def cosine_lo(x):
        return sum((-1)**k*x**(2*k)/factorial(2*k) for k in range(6))
    def sine_hi(x):
        return sum((-1)**k*x**(2*k+1)/factorial(2*k+1) for k in range(5))
    for n,h in loss.items():
        r = n*upper/84
        q = (56-n-F(h,5))*upper/84
        assert 0 < r < q < F(3,2)
        a,b,c = cosine_lo(r), cosine_lo(q), sine_hi(q)
        assert 0 < a < 1 and 0 < b < 1 and c > 0
        gap = (1+a)*b - root*(1-a)*c
        assert gap > F(1,200), (n,gap)
    print("Three radius tests passed with exact lower bounds greater than 1/200.")

def product():
    # Units of 1/840 turn. The open cells between integer positions have
    # no fewer available arcs than either endpoint, and the same holds
    # for disc semicircles in units of 1/28 turn.
    arcs = [[],[],[]]
    for i,j,c,n,d in rows:
        arcs[i].append((5*c,5*n,d))
        arcs[j].append(((5*c+420)%840,5*(56-n)-loss[n],d))
    def active(t,c,r,N):
        return min((t-c)%N,(c-t)%N) < r
    ntests = 0
    for group in arcs:
        for t in range(840):
            colors = [d for c,r,d in group if active(t,c,r,840)]
            assert len(colors) >= 3
            for y in range(28):
                assert any(active(y,d,7,28) for d in colors), (group,t,y,colors)
                ntests += 1
    print(f"Fourteen directions. All {ntests} angular grid pairs covered strictly.")

if __name__ == "__main__":
    five()
    radius()
    product()
