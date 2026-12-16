"""All ties and partial sums of absolute errors for three kinds of projections.
Inputs are twice their value, so half-integers are tested exactly.
"""
from itertools import combinations, combinations_with_replacement, accumulate
from graphs import degree, threshold, square
from laplacian import conjugate


def predicted(x, lap=False, connected=False):
    n = len(x)
    deg = [0]*n
    ties = []
    for i,j in combinations(range(n),2):
        # For spectra, (i,j) acts on positions i and j-1.
        gain = (x[i]+x[j-1]-2*(i+j+1) if lap
                else x[i]+x[j]-2*(i+j))
        if gain>0 or (connected and i==0):
            deg[i] += 1
            deg[j] += 1
        elif gain==0:
            ties.append((i,j))
    for mask in range(1<<len(ties)):
        d = deg.copy()
        for p,(i,j) in enumerate(ties):
            if mask & (1<<p):
                d[i] += 1
                d[j] += 1
        y = conjugate(d) if lap else d
        yield tuple(2*v for v in y)


def partial(x,t):
    return list(accumulate(sorted((abs(u-v) for u,v in zip(x,t)),reverse=True)))


def cases(n,lap=False,connected=False):
    targets = []
    for g in threshold(n,connected):
        d = degree(g)
        if lap:
            d = conjugate(d)
        targets.append(tuple(2*u for u in d))
    count = 0
    tied = 0
    for raw in combinations_with_replacement(range(-1,2*n+1),n):
        x = raw[::-1]
        scores = [square(x,t) for t in targets]
        closest = min(scores)
        theory = set(predicted(x,lap,connected))
        assert theory == {t for t,v in zip(targets,scores) if v==closest}
        u = partial(x,next(iter(theory)))
        for t in targets:
            v = partial(x,t)
            assert all(a<=b for a,b in zip(u,v))
            if t in theory:
                assert u == v
        tied += len(theory)>1
        count += 1
    return count,tied


if __name__=='__main__':
    for n in range(2,7):
        print(n,'(inputs,tied)', 'degree',cases(n), 'spectral',cases(n,True),
              'connected degree',cases(n,False,True))
