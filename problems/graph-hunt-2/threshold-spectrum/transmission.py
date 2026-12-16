"""Direct small graph checks and the finite cases in the transmission proof."""
from graphs import connected, degree, distances, graph, rooted, threshold, transmission, tree, square


def path_vector(n):
    return tuple(sorted(i*(i+1)//2+(n-1-i)*(n-i)//2 for i in range(n)))


def star_vector(n):
    return (n-1,)+(2*n-3,)*(n-1)


def value(t):
    # Optional edges are indexed from 1 in this zero-based implementation.
    n = len(t)
    b = [2*n-2-x-i for i,x in enumerate(t)]
    ans = square(t, star_vector(n))
    p = [0]
    for x in b:
        p.append(p[-1]+x)
    j = n-1
    for i in range(1, n):
        while j>i and b[i]+b[j] <= 0:
            j -= 1
        if j<=i:
            break
        ans -= 2*((j-i)*b[i]+p[j+1]-p[i+1])
    return ans


def small():
    for n in range(2, 7):
        targets = [transmission(g) for g in threshold(n, True)]
        best, kinds = -1, set()
        count = 0
        for g, _ in connected(n):
            v = transmission(g)
            empirical = min(square(v, z) for z in targets)
            assert empirical == value(v)
            count += 1
            if empirical > best:
                best, kinds = empirical, set()
            if empirical == best:
                kinds.add(degree(g))
        print(n, 'connected', count, 'maximum', best, 'degree lists', sorted(kinds))


def path_check():
    for n in range(4, 15):
        star = star_vector(n)
        path = path_vector(n)
        maximum = square(star, path)
        high = -1
        for t in rooted(n):
            g = tree(t)
            v = transmission(g)
            assert 4*n-6 <= v[1]+v[2]
            assert value(v) == square(v, star)
            assert value(v) <= maximum
            assert (value(v)==maximum) == (max(map(len,g))==2)
            d = degree(g)
            if d[0] != n-1:
                assert value(v) >= n*n-5*n+8
                assert (value(v)==n*n-5*n+8) == (d[0]==n-2)
            if d[0] > 2:
                bound = (v[0]-n+1)**2 + sum(
                    max((n-2)**2,(x-2*n+3)**2) for x in v[1:])
                high = max(high, bound)
        cyc = graph(n, ((i, (i+1)%n) for i in range(n)))
        cycle = square(transmission(cyc), star)
        print(n, 'rooted', len(rooted(n)), 'nonpath bound', high,
              'cycle bound', cycle, 'path', maximum)
        if n >= 7:
            assert max(high,cycle)<maximum


def girth(g):
    best = len(g)+1
    for u,row in enumerate(g):
        for v in sorted(row):
            if u>=v:
                continue
            row.remove(v)
            g[v].remove(u)
            d = distances(g,u)[v]
            if d >= 0:
                best = min(best, d+1)
            row.add(v)
            g[v].add(u)
    return best


def family(k):
    edges = []
    for x in range(3):
        for j in range(k):
            u = 3+3*(k*x+j)
            edges += [(x,u), (u,u+1), (u,u+2),
                      (u+1,(x+1)%3), (u+2,(x+2)%3)]
    return graph(3+9*k, edges)


if __name__ == '__main__':
    small()
    path_check()
    for k in (4,5,10):
        g = family(k)
        t = transmission(g)
        print('girth', girth(g), 'size', len(g), 'first', t[:3],
              'improvement', square(t,star_vector(len(g)))-value(t))
        assert girth(g)==6 and value(t)<square(t,star_vector(len(g)))
        assert [sum(distances(g,i)) for i in range(3)] == [17*k+6]*3
