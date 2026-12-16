"""Exact tests for the occupation estimate, including clocks with possible failure."""
from fractions import Fraction as F
from itertools import product


def returns(P,i):
    # Probability of returning to i before the first tick by monotone elimination.
    C = [list(row[:-1]) for row in P]
    for j in range(len(C)):
        if j==i or C[j][j]==1:
            continue
        W = [k for k in range(len(C)) if k!=j]
        for u in W:
            for v in W:
                C[u][v] += C[u][j]*C[j][v]/(1-C[j][j])
        for u in W:
            C[u][j] = C[j][u] = F(0)
        C[j][j] = F(0)
    return C[i][i]


def trial(P):
    d = len(P)
    for i in range(d):
        a = returns(P,i)
        states = {(0,0):F(1)}
        for t in range(1,10):
            out,hits = {},{}
            for (j,count),mass in states.items():
                c = count+(i==j)
                for k,z in enumerate(P[j]):
                    if not z:
                        continue
                    if k==d:
                        hits[c] = hits.get(c,F(0))+mass*z
                    else:
                        out[k,c] = out.get((k,c),F(0))+mass*z
            states = out
            assert sum(w/((1-a)*a**(j-1)) for j,w in hits.items() if j)<=1
            if t>d:
                p = sum(hits.values(),F(0))
                # J(t/d)^d is rational.
                assert p**d <= F(d,t)**d * F(t-d,t)**(t-d)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    for d in (1,2,3):
        rows = [[F(x,2) for x in z] for z in product(range(3),repeat=d+1)
                if sum(z)==2]
        for P in product(rows,repeat=d):
            trial(P)
        print("states",d,"clocks",len(rows)**d)
    for j in range(1,13):
        u = F(j,12)
        for k in range(-j,j+1):
            w = F(k,12)
            top = 1-w if w>=0 else (1-u)*(1-w)/(1-u-w)
            for start in (0,top):
                a = start
                b = (1-u)*(1-w)+(u+w-1)*a
                for L in range(3,26):
                    a,b = b,(u+w)*b-u*w*a
                    if L%2 and L>=5:
                        h = (L+1)//2
                        bound = F(h-1,h)**(h-1)/h
                        assert b<=bound
                        if w<0 and start==top:
                            assert b==start*u*(-w)*(u**(L-2)+(-w)**(L-2))/(u-w)
    print("Two-state spectral endpoints checked for 168 eigenvalue pairs.")
    print("Occupation and fractional upper bounds through step 9 passed.")
