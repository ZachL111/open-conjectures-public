"""Finite rational checks of the cycle and cutting estimates."""
from fractions import Fraction as F
from itertools import combinations,permutations,product
from math import prod


def det(A):
    if not A:
        return F(1)
    return sum((-1)**i*v*det([r[:i]+r[i+1:] for r in A[1:]])
               for i,v in enumerate(A[0]))


def minor(Q,V):
    return det([[F(i==j)-Q[i][j] for j in V] for i in V])


def project(Q,U):
    C = [row[:] for row in Q]
    for i in U:
        C = [[C[j][k]+C[j][i]*C[i][k]/(1-C[i][i])
              for k in range(len(Q))] for j in range(len(Q))]
    return C


def weight(w,C):
    return prod(C[i][j] for i,j in zip(w,w[1:]+w[:1]))


def total_simple(C,S):
    # Each directed cycle rooted at its smallest vertex.
    return sum(weight((V[0],)+p,C) for k in range(1,len(S)+1)
               for V in combinations(sorted(S),k) for p in permutations(V[1:]))


def classify(w,S):
    """Return the number of S visits, S-simplicity and internal repetition."""
    visits = [v for v in w if v in S]
    if not visits:
        return 0,False,False
    if len(set(visits)) < len(visits):
        return len(visits),False,False
    start = w.index(visits[0])
    seen = set()
    for v in w[start:]+w[:start]:
        if v in S:
            seen.clear()
        elif v in seen:
            return len(visits),True,True
        else:
            seen.add(v)
    return len(visits),True,False


def log_lower(z):
    assert z >= 1
    h = (z-1)/(z+1)
    return 2*sum(h**k/k for k in range(1,100,2))


def direct_series(Q,S,q):
    # Product of diagonal return series as the chosen states are removed.
    V = set(range(len(Q)))
    a = [F(1)]+[F(0)]*q
    for i in sorted(S):
        row = [F(i==j) for j in range(len(Q))]
        b = [F(1)]
        for _ in range(q):
            row = [sum(row[u]*Q[u][j] for u in V) if j in V else F(0)
                   for j in range(len(Q))]
            b.append(row[i])
        a = [sum(a[j]*b[r-j] for j in range(r+1)) for r in range(q+1)]
        V.remove(i)
    return a


def audit(M,den,S):
    V = set(range(len(M)))
    d,s = len(V),len(S)
    Q = [[F(z,den) for z in row] for row in M]
    C = project(Q,V-S)
    Z = minor(Q,V-S)/minor(Q,V)
    assert Z*minor(C,S) == 1
    E = total_simple(C,S)
    series = direct_series(Q,S,2*d-s+1)
    a = [F(0)]
    classes = [0]*4
    count = 0
    for q in range(1,2*d-s+2):
        r = q+s-d
        # Index 0 is the retained cycle family. Others follow Proposition 3.
        mass = [0]*4
        simple = 0
        for w in product(V,repeat=q):
            k,unique,inside = classify(w,S)
            if not k:
                continue
            wt = weight(w,M)
            if unique:
                simple += wt
            j = 1 if not unique else 0 if k>=r else 3 if inside else 2
            mass[j] += wt
        scale = F(1,q*den**q)
        E -= simple*scale
        A = sum(a)
        a.append(sum(mass)*scale)
        assert E >= 0
        assert series[q] == sum(k*a[k]*series[q-k] for k in range(1,q+1))/q
        if r < 1:
            continue
        count += 1
        for j in range(4):
            classes[j] += int(mass[j] > 0)
        x,u,v,w = (m*scale for m in mass)
        R = max(1,d//r)
        assert x < R
        assert u+v <= A*A/2
        assert w*F(172,100) <= A+E
        assert log_lower(Z*(1-x/R)**R) >= A+E+u+v+w
        assert series[q]/Z <= F(R,R+1)**(R+1)
    return count, classes


def blocks(d,r):
    # Vieira and Budroni, Fig. 4, zero initial offset.
    R = d//r
    mass = [F(1)]+[F(0)]*d
    for t in range(1,d+r+1):
        nxt = [F(0)]*(d+1)
        for j in range(d):
            if j<R*r and (j+1)%r == 0:
                nxt[j+1-r] += mass[j]/(R+1)
                nxt[j+1] += mass[j]*R/(R+1)
            else:
                nxt[j+1] += mass[j]
        mass = nxt
    assert mass[-1] == F(R,R+1)**(R+1)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for M,den in (([[2,3],[1,2]],6),
                  ([[1,2,1],[3,1,2],[2,1,2]],7),
                  ([[1,2,3,4],[4,2,3,1],[1,3,2,3],[2,4,3,1]],12)):
        cases, kinds = 0, [0]*4
        for bits in range(1,1<<len(M)):
            S = {i for i in range(len(M)) if bits>>i & 1}
            c, a = audit(M,den,S)
            cases += c
            kinds = [a+b for a,b in zip(kinds,a)]
        print("dimension",len(M),"cases",cases,"nonempty classes",kinds,flush=True)
    for d in range(1,31):
        for r in range(1,d+1):
            blocks(d,r)
    print("465 block constructions attained the bound.")
