"""Reproduce rigorous examples for the interpolation minimum, using only integers.

All nodes in the file are supplied as numerators over 10**84.
The argument for converting the checks to enclosures is in the paper.
No part of the general uniqueness or value theorem needs these examples.
"""
from math import gcd, prod
from pathlib import Path

R = 10**84
S = 10**115
DIGITS = 90


def data(X):
    """Return the common moment denominator, scaled b_i, and scaled P'(x_i)."""
    n = len(X)
    Y = [1]
    for x in X:
        Y = [-x*Y[0]] + [R*b-x*a for b,a in zip(Y,Y[1:])] + [R*Y[-1]]
    D = 1
    for j in range(1,2*n+1,2):
        D = D*j//gcd(D,j)
    moments = [0 if j%2 else 2*(D//(j+1)) for j in range(2*n)]
    C = [sum(v*k for v,k in zip(Y,moments[j:])) for j in range(n)]
    B = []
    W = []
    for i,x in enumerate(X):
        # Exact division by Rt-x, in descending order of degree.
        t = Y[-1]//R
        b = C[-1]*t
        for j in range(n-2,-1,-1):
            t = (Y[j+1]+x*t)//R
            b += C[j]*t
        B.append(b)
        W.append(prod(x-y for j,y in enumerate(X) if j!=i))
    return D,B,W


def evaluate(X, validate=True):
    n = len(X)
    D,B,W = data(X)
    E = [D*w*w for w in W]
    if validate:
        assert 4 <= n <= 100 and X[0] == -R and X[-1] == R
        assert all((y-x)*10**6 >= R for x,y in zip(X,X[1:]))
        span = B[0]-B[-1]
        assert span > 0
        assert all((b-c)*10**20 >= span for b,c in zip(B,B[1:]))
        assert all(span*10**10 >= 2*R*e for e in E[1:-1])
    total = 0
    grad = [0]*n
    for i,x in enumerate(X):
        for j in range(i+1,n):
            gap = X[j]-x
            z = 2*S*(B[i]-B[j])
            f = z//(gap*E[i]) + z//(gap*E[j])
            total += f
            h = (R*f)//gap
            grad[i] -= h
            grad[j] += h
    if validate:
        err = (n-1)*(2*10**6+1)
        assert sum(abs(g)+err for g in grad[1:-1]) <= S//10**60
    return total,grad


def certify(X):
    n = len(X)
    total,_ = evaluate(X)
    unit = S//(10**DIGITS)
    lo = (total-S//10**96)//unit
    hi = (total+n*(n-1))//unit
    assert lo == hi
    s = str(lo)
    return s[:-DIGITS]+'.'+s[-DIGITS:]


def load():
    rows = Path(__file__).with_name('nodes.txt').read_text().splitlines()
    assert len(rows)==97
    for n,line in enumerate(rows,4):
        index,*positive = map(int,line.split())
        assert index == n and len(positive)==(n-2)//2
        assert positive[0]>0
        yield ([-R]+[-a for a in reversed(positive)]+[0]*(n%2)
               +positive+[R])


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Keep assertions enabled.')
    for X in load():
        print(len(X),certify(X),flush=True)
