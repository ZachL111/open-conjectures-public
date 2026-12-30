"""Independent exact verifier for the 4--100 node examples.

This program uses neither the code nor the gradient computation in values.py.
We evaluate the polynomial
    H(X) = D ∫ (Z(Rt) − Z(X))/(Rt−X) dt,   Z(u) = ∏ (u−X_i)^2.
At a double root X_i the value is D ∫ Y Y_i and its derivative is D ∫ Y_i².
All operations are on integers. The gradient used here is obtained by
differentiating ∫ L_i² separately in each coordinate.
"""
from math import lcm, prod
from pathlib import Path

BASE = Path(__file__).resolve().parent
R, S = 10**84, 10**109
TOL = 10**96


def divide(n, X):
    D = lcm(*range(1, 2*n+1, 2))
    Z = [1]
    for a in X:
        for _ in range(2):
            Z = [u-a*v for u,v in zip([0]+Z,Z+[0])]
    E, B, C = [], [], []
    for a in X:
        c = b = t = 0
        q = 1
        for j in reversed(range(2*n)):
            weight = 0 if j%2 else 2*(D//(j+1))
            c, b = R*c + t*weight, R*b + q*weight
            t, q = a*t + q, a*q + Z[j]
        assert q == t == 0
        B.append(b)
        C.append(c)
        E.append(D*prod((a-u)**2 for u in X if u!=a))
    return E, B, C


def run(n, coords, output):
    assert coords[0]==str(n)==output[0]
    p = list(map(int,coords[1:]))
    X = [-R]+[-a for a in p[::-1]]+[0]*(n%2)+p+[R]
    assert len(X)==n and len(output[1].split('.')[1])==90
    gap = min(b-a for a,b in zip(X,X[1:]))
    assert gap*10**6 >= R
    E, B, C = divide(n,X)
    span = B[0]-B[-1]
    assert span>0
    adj = min(a-b for a,b in zip(B,B[1:]))
    assert adj*10**20 >= span
    qmin = max(E[1:-1])*2*R
    assert qmin <= span*10**10
    approx = sum(c*S//e for c,e in zip(C,E))
    unit = S//10**90
    trunc = int(output[1].replace('.',''))
    assert trunc*unit <= approx-S//TOL <= approx+n < (trunc+1)*unit
    error = 0
    for k in range(1,n-1):
        der = 0
        for i in range(n):
            if k==i:
                continue
            gap_ki = X[k]-X[i]
            M, residue = divmod(B[i]-B[k], gap_ki)
            assert M>0 and residue==0
            der += 2*S*R*M//(E[i]*gap_ki)
            der += -2*S*R*C[k]//(E[k]*gap_ki)
        error += max(abs(der), abs(der+2*(n-1)))
    assert error*10**60 <= S
    print(n, 'gap', gap/R, 'adj', adj/span, 'minimum_qm',span/qmin,
          'gradient',error/S, 'ok', flush=True)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Keep assertions enabled.")
    nodes = (BASE/'nodes.txt').read_text().strip().splitlines()
    minima = (BASE/'minima.txt').read_text().strip().splitlines()
    assert len(nodes)==len(minima)==97
    for n,(x,y) in enumerate(zip(nodes,minima),4):
        run(n,x.split(),y.split())
