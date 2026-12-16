"""Independent exact checks by integer transition powers through time six."""
from itertools import combinations, combinations_with_replacement, product
from math import gcd


def matrices(n, number):
    # Symmetric flow matrices including loops, connected support.
    pairs = list(combinations_with_replacement(range(n), 2))
    for weights in product(range(number), repeat=len(pairs)):
        w = [[0]*n for _ in range(n)]
        for (i,j),v in zip(pairs,weights):
            w[i][j] = w[j][i] = v
        reached = {0}
        for _ in range(n-1):
            reached |= {j for i in reached for j in range(n) if w[i][j]}
        if len(reached)==n:
            yield w


def check(w):
    d = [sum(row) for row in w]
    n, total = len(w), sum(d)
    scale = 1
    for m in d:
        scale = scale*m//gcd(m,scale)
    P = [[x*(scale//m) for x in row] for row,m in zip(w,d)]
    D = scale**6
    all_sets = [list(combinations(range(n),k)) for k in range(1,n+1)]
    targets = [(s,sum(d[i] for i in s)) for layer in all_sets for s in layer]
    tests = restricted = 0
    for x,m in enumerate(d):
        L = [[D*int(z==x) for z in range(n)]]
        for _ in range(6):
            next_row = []
            for col in zip(*P):
                t = sum(a*b for a,b in zip(L[-1],col))
                value, rem = divmod(t,scale)
                assert rem==0
                next_row.append(value)
            assert sum(next_row)==D
            L.append(next_row)
        for r in range(1,8):
            for times in combinations(range(7),r):
                best = [max(L[t][i] for t in times) for i in range(n)]
                S = sum(best)
                assert S <= r*D and S*m <= total*D
                if r>2 and 2*m < total:
                    assert (r*D-S)**(r-2)*total**2 >= ((r-2)*D)**(r-2)*(2*m)**2
                    if r%2:
                        assert (r*D-S)**(r-2)*total**2 != ((r-2)*D)**(r-2)*(2*m)**2
                tests += 1
                if len({t%2 for t in times})==1:
                    for group,mass in targets:
                        V = sum(best[y] for y in group)
                        if mass<=m:
                            assert V*m <= mass*D
                        elif r==1:
                            assert V<=D
                        else:
                            assert (r*D-V)**(r-1)*mass >= ((r-1)*D)**(r-1)*m
                        restricted += 1
    return tests, restricted


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for n,number in ((2,4),(3,3),(4,2)):
        a=b=c=0
        for w in matrices(n,number):
            tests, restricted = check(w)
            a += 1
            b += tests
            c += restricted
        print("order",n,"matrices",a,"full tests",b,"restricted tests",c)
