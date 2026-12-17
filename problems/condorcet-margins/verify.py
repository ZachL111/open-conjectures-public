"""Independent finite tests for Condorcet margins. Python 3.9+ standard library."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import comb, prod

def check(v):
    if not v:
        raise ArithmeticError('failed comparison')

def mass(p):
    row = [F(1)]
    for x in p:
        row = [b*(1-x) + a*x for a,b in zip([0]+row,row+[0])]
    return row

def determinant(a):
    a = [r[:] for r in a]
    n = len(a)
    s = F(1)
    for i in range(n):
        v = a[i][i]
        s *= v
        for j in range(i+1,n):
            r = a[j][i]/v
            for k in range(i,n):
                a[j][k] -= r*a[i][k]
    return s

def slice_check(u,h,z):
    # z is exp(x)
    n = len(u)
    delta = n-2*h
    g = [1+(z-1)*v for v in u]
    p = [z*v/w for v,w in zip(u,g)]
    J = []
    for i,w in enumerate(g):
        row = [(int(i==j)-int(i==n-1))*z/w**2 for j in range(n-1)]
        row.append(p[i]*(1-p[i]))
        J.append(row)
    V = sum(v*(1-v) for v in u)
    tilt = z**h/prod(g)
    check(determinant(J) == V*z**delta*tilt**2)
    m0,m1 = mass(u),mass(p)
    check(all(m1[j] == v*tilt*z**(j-h) for j,v in enumerate(m0)))
    pi = [v*mass(u[:i]+u[i+1:])[h-1]/m0[h] for i,v in enumerate(u)]
    B = sum((1-v)*w for v,w in zip(pi,p))
    # Differentiate from the tilted law using the centered score.
    mean = sum(p)
    deriv = sum((j-mean)*v for j,v in enumerate(m1) if j>h)
    check(deriv == m1[h]*B)
    y = sum(m1[:h+1])
    # Direct density vs beta-weight formula after changing variables.
    m = 4
    left = m*determinant(J)*(1-y)**(m-1)
    right = m*y*(1-y)**(m-1)*V*z**delta*m1[h]/(m0[h]**2*B*y)
    check(left == right*deriv)

def overlap(j,a):
    n = 2*j
    def e(h):
        return sum(prod(v) for v in combinations(a,h))
    w = [(frozenset(b),prod(a[i] for i in b)) for b in combinations(range(n),j)]
    s = sum(v for _,v in w)
    left = 0
    mean = 0
    for A,x in w:
        for B,y in w:
            r = len(A-B)
            left += x*y*F(r,r+1)
            mean += x*y*r
    check(left == e(j-1)*e(j+1))
    incl = [sum(v for A,v in w if i in A) for i in range(n)]
    check(mean == sum(v*(s-v) for v in incl))
    return len(w)**2

def main():
    counts = [0,0,0] # even, odd, extra quotas
    grid = (F(1,20), F(1,4), F(1,2), F(3,4), F(19,20))
    for n in range(2,9):
        for u in combinations_with_replacement(grid,n):
            h = int(sum(u))
            if sum(u) != h or h < n//2:
                continue
            for z in (F(1,9), F(1), F(5,2), F(123)):
                slice_check(u,h,z)
                counts[n%2 if h==n//2 else 2] += 1
    print("Exact Jacobian, tilt, derivative, beta density checks",
          "at even, odd and higher thresholds:", *counts)
    nsets = pairs = 0
    for j in range(1,5):
        for a in combinations_with_replacement((1,2,7),2*j):
            pairs += overlap(j,a)
            nsets += 1
    print("Overlap and first-moment identities:",nsets,"weights,",pairs,"ordered pairs")
    for x,cut in ((6,F(5,3)),(3,F(1))):
        z = F(x-1,x+1)
        check(2*(z+z**3/3)>cut)
    for j in range(3,1001):
        check(F(2*(j+3),2*j+3)>=1+F(1,j))
    print("Constant comparison checks through half-electorate 1000 passed.")

if __name__ == "__main__":
    main()
