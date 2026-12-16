"""Check all partial sums of the largest absolute coordinate errors."""
from itertools import accumulate
from graphs import connected, threshold, transmission, rooted, tree, graph, degree, square
from transmission import star_vector, path_vector, value


def partial(errors):
    return tuple(accumulate(sorted(errors,reverse=True)))


def dist(t, q):
    return partial(abs(a-b) for a,b in zip(t,q))


def check_small(n):
    path = path_vector(n)
    P = dist(path, star_vector(n))
    targets = list(transmission(g) for g in threshold(n,True))
    reports = {}
    count = 0
    for g,edges in connected(n):
        count += 1
        t = transmission(g)
        if t not in reports:
            rp = dist(t,min(targets,key=lambda y:square(t,y)))
            assert all(all(a<=b for a,b in zip(rp,dist(t,y))) for y in targets)
            reports[t] = tuple(x-y for x,y in zip(P,rp))
        diff = reports[t]
        if degree(g)==(2,)*(n-2)+(1,1):
            assert not any(diff)
        else:
            assert min(diff)>=0 and max(diff)>0
            if n>4:
                assert min(diff)>0
    print(n,'graphs',count,'vectors',len(reports),'minimum gaps',
          tuple(min(d) for d in zip(*(d for u,d in reports.items() if u!=path))))


def envelope(n):
    P = dist(path_vector(n),star_vector(n))
    curves = []
    for t in rooted(n):
        g = tree(t)
        if 2<max(map(len,g))<n-1:
            s = transmission(g)
            errors = [s[0]-n+1]+[max(n-3,x-2*n+3) for x in s[1:]]
            curves.append(partial(errors))
    # The two extra vectors handle a universal vertex and the cycle.
    cyc = graph(n,[(i,(i+1)%n) for i in range(n)])
    curves.extend([partial([0]+[n-2]*(n-1)),dist(transmission(cyc),star_vector(n))])
    gaps = [p-max(row) for p,row in zip(P,zip(*curves))]
    assert min(gaps)>0
    print(n,'nonpath rooted without universal',len(curves)-2,'gaps',gaps)


if __name__ == '__main__':
    for n in range(4,7):
        check_small(n)
    for n in range(7,10):
        envelope(n)
