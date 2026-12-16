"""Compare nested resampling and its parity lift with direct powers."""
from fractions import Fraction as Q
from math import isqrt


def matmul(a,b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]


def identity(n):
    return [[Q(i==j) for i in range(n)] for j in range(n)]


def mixture(mats,weights):
    return [[sum(w*x for w,x in zip(weights,entries)) for entries in zip(*rows)]
            for rows in zip(*mats)]


def check(b,den):
    # Three stationary masses with nested total weights b^(-2), b^(-1), 1.
    mu = [Q(1,b*b),Q(b-1,b*b),Q(b-1,b)]
    K = []
    for j in range(3):
        a = identity(3)
        for i in range(j+1):
            for h in range(j+1):
                a[i][h] = mu[h]/sum(mu[:j+1])
        K.append(a)
    for i,a in enumerate(K):
        for j,c in enumerate(K):
            assert matmul(a,c)==K[max(i,j)]
    z = Q(1,den)
    P = mixture(K,[1-z,z-z*z,z*z])
    A = [[P[i%3][j%3] if (i<3)!=(j<3) else Q(0) for j in range(6)] for i in range(6)]
    assert all(sum(row)==1 for row in A)
    for i in range(6):
        for j in range(6):
            assert mu[i%3]*A[i][j]==mu[j%3]*A[j][i]
    R = [identity(6)[0]]
    factor = 2*isqrt(den)
    T = (0, factor*den, factor*den*den)
    rows = []
    for t in range(T[-1]+2):
        if t in T or t-1 in T:
            C = (1-z)**t
            D = (1-z*z)**t
            expected = mixture(K,[C,D-C,1-D])[0]
            zero = [Q(0)]*3
            assert R[0]==(zero+expected if t%2 else expected+zero)
            rows.append(R[0])
        R = matmul(R,A)
    value = sum(max(col) for col in zip(*rows))
    bound = 2*(1+2*(1-Q(1,b)))
    assert 0 < bound-value < 4*(Q(1,2**factor)+Q(factor,den))
    return value


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for b in (2,3,5):
        values = [check(b,den) for den in (4,8,12)]
        assert values[0]<values[1]<values[2]
        print("b",b,"scaled lower values",[int(10**6*x) for x in values],
              "limit",2*(1+2*(1-Q(1,b))))
