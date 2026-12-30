"""Exact checks for the radius-13/2 obstruction in Section 9.

Run with assertions enabled, stock Python 3.9 or newer.
"""
from itertools import combinations
from operator import xor
from functools import reduce

from ShellCheck import popcount, M, Y, F, phi, full, support


# Orient the positive triple so that the first two signs are positive.
assert all(M[i][j]==1 for i,j in combinations(range(3),2))
u = [M[0][i]+M[1][i]-M[2][i] for i in range(276)]
assert u[:3]==[5,5,-3]
H = sum(1<<i for i,t in enumerate(u) if abs(t)>=3)
W = H^7
neg = sum(1<<i for i,t in enumerate(u) if t<0)
assert popcount(H)==59
assert reduce(xor,(F[i] for i in support(H))) == phi(Y[0]^Y[1]^Y[2])

# The long graph induced on H.
N = {i:sum(1<<j for j in support(H) if u[i]*u[j]*M[i][j]<0)
     for i in support(H)}
assert [N[i] for i in range(3)]==[4,4,3]
for i in support(W):
    assert not N[i]&7 and popcount(N[i])==10
    for j in support(W):
        if i!=j:
            assert popcount((N[i]&N[j]))==(0 if N[i]>>j&1 else 2)
print("The high set has 59 labels and the expected binary syndrome")
print("The long graph is P3 plus an SRG(56,10,0,2)")

plus = [sum((t>0)<<i for i,t in enumerate(r)) for r in M]
def pos(i,z):
    return plus[i] if z>0 else full^plus[i]


def check():
    nD,maxD=0,0
    goodB=set()
    for i,j,k in combinations(range(276),3):
        if M[i][j]*M[i][k]*M[j][k]<0:
            # Negative triple, oriented for B.  z is twice b.w.
            z=u[i]-M[i][j]*u[j]-M[i][k]*u[k]
            if abs(z) not in (5,7):
                continue
            a,b,c=pos(i,z),pos(j,-z*M[i][j]),pos(k,-z*M[i][k])
            T=(1<<i)|(1<<j)|(1<<k)
            # Outside T, majority gives the sign of the sum.
            # On T, its own term has magnitude five and wins instead.
            signs=((a&b)|(a&c)|(b&c))^T
            if (signs^neg)&H==H:
                high=(full^((a^b)|(b^c)))|T
                goodB.add(high)
        else:
            # Positive triple.  The isolated negative term is -r_c,
            # after choosing signs to make the original triple positive.
            for a,b,c in ((i,j,k),(i,k,j),(j,k,i)):
                z=u[a]+M[a][b]*u[b]-M[a][c]*u[c]
                if abs(z) not in (7,9):
                    continue
                nD+=1
                r,s,t=pos(a,z),pos(b,z*M[a][b]),pos(c,-z*M[a][c])
                # Majority is wrong precisely at label c.
                signs=((r&s)|(r&t)|(s&t))^(1<<c)
                high=(full^((r^s)|(s^t)))|(1<<i)|(1<<j)|(1<<k)
                common=high&H&(signs^neg)
                maxD=max(maxD,popcount(common))
    assert nD==119049 and maxD==38 and len(goodB)==112
    print("Outer candidates",nD,"largest common high set",maxD)
    print("Middle candidates compatible with all of H",len(goodB))


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    check()
