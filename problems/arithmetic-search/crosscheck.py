"""Alternative implementation using explicit row triples, no symmetry."""
from itertools import product
from collections import Counter
from extend import terms, CLAIMS


def valid(above,row,below):
    for j,x in enumerate(row):
        neighbors = [r[j] for r in (above,below) if r is not None]
        if j:
            neighbors.append(row[j-1])
        if j+1<len(row):
            neighbors.append(row[j+1])
        if 2*neighbors.count(x)>len(neighbors):
            return False
    return True


def direct(w):
    rows = list(product(range(2),repeat=w))
    succ = {(x,y):[z for z in rows if valid(x,y,z)]
            for x,y in product(rows,repeat=2)}
    final = [(x,y) for x,y in succ if valid(x,y,None)]
    ways = Counter((x,y) for x,y in succ if valid(None,x,y))
    yield sum(valid(None,x,None) for x in rows)
    while True:
        yield sum(ways[s] for s in final)
        nxt = Counter()
        for (x,y),cnt in ways.items():
            for z in succ[x,y]:
                nxt[y,z] += cnt
        ways = nxt


if __name__ == '__main__':
    for w in CLAIMS:
        _,a = terms(w)
        for n,(half,total) in enumerate(zip(a[1:],direct(w)),1):
            if 2*half!=total:
                raise ArithmeticError((w,n))
        print(w,'matched through',n)
