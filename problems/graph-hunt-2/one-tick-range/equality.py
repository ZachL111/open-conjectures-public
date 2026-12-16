"""Check equality by graph structure against exact absorption probabilities.

A row gives scaled no-tick transitions followed by its scaled tick probability.
Initial states are deterministic. All computations below use integers or
fractions, and enumerate graph paths independently of forward propagation.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def compositions(total, size):
    if size == 1:
        yield (total,)
        return
    for a in range(total+1):
        for row in compositions(total-a, size-1):
            yield (a,)+row


def forward(Q, start, end):
    d = len(Q)
    mass = [int(i == start) for i in range(d)]
    tick = [0]
    for _ in range(end):
        update = [sum(a*b for a,b in zip(mass, col)) for col in zip(*Q)]
        mass = update[:d]
        tick.append(update[d])
    return tick


def analyze(Q, start):
    d = len(Q)
    scale = sum(Q[0])
    assert all(sum(row) == scale and min(row) >= 0 for row in Q)
    out = [{j for j in range(d) if row[j]} for row in Q]
    reach = [out[i] | {i} for i in range(d)]
    for k in range(d):
        for i in range(d):
            if k in reach[i]:
                reach[i] |= reach[k]
    if any(not any(Q[j][-1] for j in reach[i]) for i in reach[start]):
        return None  # Some reachable state cannot tick.
    components = {frozenset(j for j in reach[i] if i in reach[j])
                  for i in reach[start]}
    cyclic = [C for C in components if len(C) > 1 or next(iter(C)) in out[next(iter(C))]]

    def paths(path):
        i = path[-1]
        if Q[i][-1]:
            yield frozenset(path)
        for j in out[i].difference(path):
            yield from paths(path+(j,))

    def cycles(path, weight):
        i = path[-1]
        # Use the least vertex as the unique cyclic root.
        for j in out[i]:
            if j == path[0]:
                yield frozenset(path), weight * Q[i][j]
            if j > path[0] and j not in path:
                yield from cycles(path+(j,), weight*Q[i][j])

    all_paths = set(paths((start,)))
    lengths = {len(P) for P in all_paths}
    if len(lengths) != 1 or not cyclic:
        return None
    groups = []
    for C in cyclic:
        walks = [(support, weight) for j in C for support,weight in cycles((j,),1)]
        if any(A.isdisjoint(B) for (A,_),(B,_) in combinations(walks,2)):
            return None
        if any(A.isdisjoint(P) for A,_ in walks for P in all_paths if P & C):
            return None
        groups.append((C, walks))
    periods = {len(A) for _,walks in groups for A,_ in walks}
    counts = {sum(bool(P & C) for C in cyclic) for P in all_paths}
    if len(periods) != 1 or len(counts) != 1:
        return None
    s, q, r = lengths.pop(), periods.pop(), counts.pop()
    if any((r+1)*sum(w for _,w in walks) != scale**q for C,walks in groups):
        return None
    return s,q,r


def is_cycle(Q,start,k):
    d, scale = len(Q), sum(Q[0])
    seen, x = set(), start
    for _ in range(d-1):
        if x in seen or scale not in Q[x][:-1]:
            return False
        seen.add(x)
        x = Q[x].index(scale)
    return x not in seen and Q[x][-1]*k == scale and Q[x][start]*k == (k-1)*scale


def clock(Q, start=0):
    d, scale = len(Q), sum(Q[0])
    obs = forward(Q,start,4*d)
    stats = analyze(Q,start)
    early = later = 0
    for L in range(d+1,2*d+1):
        r = d//(L-d)
        lhs, rhs = obs[L]*(r+1)**(r+1), scale**L*r**(r+1)
        assert lhs <= rhs
        model = stats is not None and stats[2] == r and sum(stats[:2]) == L
        assert (lhs == rhs) == model, (Q, stats, L)
        if model:
            s,q,_ = stats
            early += 1
            assert L-d <= q <= d//r
            for j,p in enumerate(obs):
                a,b = divmod(j-s,q)
                mass = (F(comb(r+a-1,a)*r**r,(r+1)**(r+a))
                        if a >= 0 and b == 0 else 0)
                assert F(p,scale**j) == mass
    for k in (2,3,4):
        lhs = obs[k*d]*k**k
        rhs = scale**(k*d)*(k-1)**(k-1)
        assert lhs <= rhs
        assert (lhs == rhs) == is_cycle(Q,start,k)
        later += int(lhs == rhs)
    return early,later


def examples(limit):
    # Enhanced blocks of Vieira and Budroni, with the offset q-(L-d)
    # for each candidate period in the equality theorem.
    count = 0
    for d in range(1,limit+1):
        for r in range(1,d+1):
            R = d//r
            for q in range(r,d//R+1):
                Q = [[0]*(d+1) for _ in range(d)]
                for i in range(d):
                    Q[i][i+1] = R+1
                    if i < R*q and (i+1)%q == 0:
                        Q[i][i+1] -= 1
                        Q[i][i+1-q] += 1
                assert analyze(Q,q-r) == (d+r-q,q,R)
                assert clock(Q,q-r)[0]
                count += 1
    print("Examples through",limit,"states:",count)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for d, scale in [(1,2),(2,3),(3,2),(3,3),(3,4),(4,2)]:
        count = early = later = 0
        for Q in product(tuple(compositions(scale,d+1)),repeat=d):
            a,b = clock(Q)
            early += a
            later += b
            count += 1
        print("d",d,"denominator",scale,"clocks",count,
              "early equalities",early,"multiples",later,flush=True)
    example = [[0,1,1,0,0,0],[0,0,0,2,0,0],[0,0,0,2,0,0],
               [0,0,0,0,2,0],[1,0,0,0,0,1]]
    assert analyze(example,0) == (4,4,1)
    assert clock(example)[0]
    print("Five-state branching example passed")
    examples(20)
