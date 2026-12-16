"""Integer Laplacian characteristic polynomials and distances to all threshold graphs."""
from itertools import combinations_with_replacement
from graphs import connected, degree, square, threshold


def conjugate(d):
    return tuple(sum(x>=k for x in d) for k in range(1, len(d)+1))


def projection(x):
    # Positive parts indexed by pairs i<=j up to n-1, with one-based indices.
    a = [v-i for i,v in enumerate(x[:-1],1)]
    p = [0]
    for v in a:
        p.append(p[-1]+v)
    total = sum(v*v for v in x)
    j = len(a)-1
    for i,v in enumerate(a):
        while j>=i and a[j]+v<=0:
            j -= 1
        if j<i:
            break
        total -= 2*((j-i+1)*v+p[j+1]-p[i])
    return total


def charpoly(g):
    # Newton trace identities. Compute det(X I - L) in descending order.
    n = len(g)
    a = [[int(i==j) for j in range(n)] for i in range(n)]
    c = [1]
    traces = []
    for k in range(1,n+1):
        a = [[len(row)*a[i][j]-sum(a[w][j] for w in row)
              for j in range(n)] for i,row in enumerate(g)]
        traces.append(sum(a[i][i] for i in range(n)))
        s = -sum(c[j]*traces[k-1-j] for j in range(k))
        assert s%k == 0
        c.append(s//k)
    return tuple(c)


def prodpoly(roots):
    p = [1]
    for r in roots:
        p = [x-y*r for x,y in zip(p+[0], [0]+p)]
    return tuple(p)


def all_lists():
    for n in range(1,9):
        z = []
        for g in threshold(n):
            x = conjugate(degree(g))
            assert charpoly(g) == prodpoly(x)
            z.append(x)
        count = 0
        for seq in combinations_with_replacement(range(n+1),n-1):
            x = seq[::-1]+(0,)
            assert projection(x) == min(square(x,t) for t in z)
            count += 1
        print(n, len(z), 'threshold graphs, inputs', count)


def examples():
    for n in range(4,7):
        targets = list(map(degree, threshold(n)))
        def degree_dist(d):
            return min(square(d,e) for e in targets)
        integral = {}
        for seq in combinations_with_replacement(range(1,n+1),n-1):
            x = seq[::-1]+(0,)
            integral[prodpoly(x)] = x
        known = {}
        equal = {}
        seen = set()
        count = 0
        for g,edges in connected(n):
            d = degree(g)
            p = charpoly(g)
            if (d,p) in seen:
                continue
            seen.add((d,p))
            a = degree_dist(d)
            if p in known and known[p][0]!=a:
                print('equal spectra', n, p, known[p],(a,d,edges))
                count += 1
            known[p] = (a,d,edges)
            if p in integral:
                x = integral[p]
                v = projection(x)
                if d in equal and equal[d][0]!=v:
                    print('equal degrees', n, d, equal[d], (v,x,edges))
                equal[d] = (v,x,edges)
        print(n,len(seen),'distinct pairs of degree lists and polynomials, different degree distances',count)


def seven():
    # A pinned pair discovered by adding a vertex to six-vertex graphs.
    from graphs import graph
    ga = graph(7, [(0,2),(0,3),(0,5),(1,2),(1,3),(1,4),(1,6),(2,6),(3,6),(4,6)])
    gb = graph(7, [(0,1),(0,4),(0,5),(1,2),(1,3),(2,3),(0,6),(1,6),(4,6),(5,6)])
    c = charpoly(ga)
    assert c == charpoly(gb) == (1,-20,158,-624,1277,-1244,420,0)
    t = list(map(degree,threshold(7)))
    a,b = [min(square(degree(g),d) for d in t) for g in [ga,gb]]
    assert (a,b)==(4,8)
    print('connected cospectral witness', c, degree(ga), a, degree(gb), b)


if __name__ == '__main__':
    all_lists()
    examples()
    seven()
