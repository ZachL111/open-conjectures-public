"""Exact lower certificate for the finite birth and death chain."""
from fractions import Fraction as F


def certificate(a=40,b=3,k=256,r=310):
    grid = 1 << 32
    prev = [grid*int(j == 0) for j in range(-a,b+1)]
    for _ in range(k):
        # Eliminate in increasing order, writing v_j = d_j + c_j v_{j+1}.
        c, d = [F(0)], [F(0)]
        for j in range(-a, b+1):
            right = F(4)**(-j)
            left = 2*right if j > -a else 0
            denom = r + right + left*(1-c[-1])
            c.append(right/denom)
            d.append((r*prev[j+a] + left*d[-1])/denom)
        v = [F(0)]*(a+b+2)
        for i in reversed(range(a+b+1)):
            v[i] = d[i+1] + c[i+1]*v[i+1]
        for i, j in enumerate(range(-a, b+1)):
            left = 2*(v[i]-v[i-1]) if i else 0
            assert r*(prev[i]-v[i]) == F(4)**(-j)*(left+v[i]-v[i+1])
        prev = [int(x//1) for x in v[:-1]]
    return prev[0], grid


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    num, den = certificate()
    print("Lower bound", num, "/", den)
    assert F(num,den) > F(3393,10000)
    print("All equations and lower bound passed.")
