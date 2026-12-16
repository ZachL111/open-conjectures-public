"""Compare no-tick propagation and a return expansion in integer weights."""
from fractions import Fraction as F
from itertools import permutations,product
from math import comb


def direct(Q, start, N):
    n = len(Q)
    h = [int(i==start) for i in range(n)]
    hit = [0]
    for _ in range(N):
        h = [sum(x*y for x,y in zip(h,col)) for col in zip(*Q)]
        hit.append(h[-1])
        h[-1] = 0
    return hit


def conv(p,q,N):
    return [sum(p[j]*q[r-j] for j in range(r+1)) for r in range(N+1)]


def loops(Q,i,forbidden,N):
    # Walks returning to i before any forbidden state. The empty walk is included.
    h = [int(v==i) for v in range(len(Q))]
    a = [1]
    for _ in range(N):
        h = [0 if j in forbidden else sum(x*y for x,y in zip(h,col))
             for j,col in enumerate(zip(*Q))]
        a.append(h[i])
    return a


def expanded(Q,start,N):
    # Path factorization from Norris, Peres and Zhai, preprint section 4.
    d = len(Q)-1
    total = [0]*(N+1)
    for k in range(d):
        for mid in permutations([i for i in range(d) if i!=start],k):
            V = (start,)+mid+(d,)
            weight = 1
            for i,j in zip(V,V[1:]):
                weight *= Q[i][j]
            if not weight:
                continue
            a = [0]*(k+1)+[weight]+[0]*(N-k-1)
            for s,i in enumerate(V[:-1]):
                a = conv(a,loops(Q,i,set(V[:s])|{d},N),N)
            total = [x+y for x,y in zip(total,a)]
    return total


def test(Q,D,start,N):
    d = len(Q)-1
    a = direct(Q,start,N)
    assert a == expanded(Q,start,N)
    equal = []
    B = F(d,d+1)**(d+1)
    for t in range(d+1,N+1):
        prob = F(a[t],D**t)
        assert prob <= B
        if prob == B:
            equal.append(t)
    return equal


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    for d,D in ((1,2),(2,3),(3,2)):
        rows = [row for row in product(range(D+1),repeat=d+1) if sum(row)==D]
        equal = 0
        for R in product(rows,repeat=d):
            Q = list(R)+[[0]*d+[D]]
            for start in range(d):
                times = test(Q,D,start,9)
                if times:
                    assert times == [d+1]
                    equal += 1
        print("states",d,"denominator",D,"cases",len(rows)**d*d,"equalities",equal)
    for d in range(1,8):
        Q = [[int(i==j)+d*int(j==i+1) for j in range(d+1)] for i in range(d)]
        Q.append([0]*d+[d+1])
        assert test(Q,d+1,0,d+6)==[d+1]
    for s in range(1,16):
        prev = F(s,s+1)**(s+1)
        for k in range(2,50):
            cur = comb(s+k-1,k)*F(s,s+k)**s*F(k,s+k)**k
            assert cur < prev
            prev = cur
    print("One-way clocks through 7 states and 720 rank comparisons passed.")
