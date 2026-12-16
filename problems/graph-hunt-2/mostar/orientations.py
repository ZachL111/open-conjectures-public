"""Check every direction of every graph6 representative supplied on stdin."""
from rank_scan import parse
import sys


def test(G):
    n = len(G)
    dist = []
    for s in range(n):
        q = [s]
        d = [None]*n
        d[s] = 0
        for x in q:
            for v in G[x]:
                if d[v] is None:
                    d[v] = d[x]+1
                    q.append(v)
        if len(q) != n:
            raise ValueError('connected graph expected')
        dist.append(d)
    edges = [(x,v) for x in range(n) for v in G[x] if x<v]
    # For each x tabulate the possible centers at each integer radius.
    balls = [[sum(1<<y for y,a in enumerate(d) if a<=r) for r in range(n)] for d in dist]
    change = [[2*(d[u]-d[v]) for d in dist] for u,v in edges]
    B = [sum(1+d[v]-d[u] for u,v in edges) for d in dist]
    prev = 0
    for i in range(1<<len(edges)):
        if i:
            code = i^(i>>1)
            j = (prev^code).bit_length()-1
            sgn = 1 if (code>>j)&1 else -1
            B = [a+sgn*b for a,b in zip(B,change[j])]
            prev = code
        common = (1<<n)-1
        for x, b in enumerate(B):
            common &= balls[x][min(n-1,b//2)]
        if not common:
            raise ArithmeticError((G,i,B))
    return 1<<len(edges)


if __name__ == '__main__':
    count = total = 0
    for row in sys.stdin:
        total += test(parse(row.strip()))
        count += 1
    print(count,'graphs,',total,'orientations, common center exists for each')
