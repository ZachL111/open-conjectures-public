"""Exhaust all proper cyclic quotients of subgroups of the listed groups."""
from collections import Counter
from itertools import permutations, product


def subgroups(T):
    found = {frozenset({0})}
    todo = list(found)
    while todo:
        h = todo.pop()
        for x in set(range(len(T))) - h:
            gens = h | {x}
            seen = {0}
            stack = [0]
            while stack:
                y = stack.pop()
                for z in gens:
                    yz = T[y][z]
                    if yz not in seen:
                        stack.append(yz)
                        seen.add(yz)
            b = frozenset(seen)
            if b not in found:
                found.add(b)
                todo.append(b)
    return found


def test(name, elts, mul):
    idx = {x:i for i,x in enumerate(elts)}
    T = [[idx[mul(a,b)] for b in elts] for a in elts]
    assert T[0] == list(range(len(T)))
    inv = [r.index(0) for r in T]
    subs = subgroups(T)
    def conjugate(x, K):
        return frozenset(T[T[x][k]][inv[x]] for k in K)
    count = 0
    small = Counter()
    for I in subs:
        for K in subs:
            if not K < I or not all(conjugate(x,K) == K for x in I):
                continue
            # I/K cyclic iff some x avoids all intermediate proper subgroups.
            if not (I - set().union(*(J for J in subs if K <= J < I))):
                continue
            count += 1
            U = set().union(*(conjugate(x,I-K) for x in range(len(T))))
            if len(U) >= len(I):
                continue
            M,r = divmod(len(I),len(I)-len(U))
            assert not r and M >= 2
            # I is normal in its normal closure iff each conjugate normalizes I.
            C = {conjugate(x,I) for x in range(len(T))}
            assert all(conjugate(y,I) == I for J in C for y in J)
            small['common' if len(C)==1 else 'distinct'] += 1
    print(name,'subgroups',len(subs),'cyclic quotients',count,
          'below cutoff',sum(small.values()),'distinct stabilizers',small['distinct'])
    return count,sum(small.values()),small['distinct']


if __name__ == '__main__':
    results = []
    for n in (3,4,5):
        results.append(test(f'S{n}',list(permutations(range(n))),lambda a,b:tuple(a[x] for x in b)))
    for n in (4,6,8,9,10,12,16,18):
        results.append(test(f'D{2*n}',list(product(range(n),range(2))),
                            lambda a,b:((a[0]+(-1)**a[1]*b[0])%n,a[1]^b[1])))
    for n in (3,4,5):
        results.append(test(f'C2^{n}',list(range(2**n)),lambda a,b:a^b))
    for m in (2,3,4,5):
        # (C2 x Cm x Cm) semidirect C2, swapping the last two factors.
        def multiply(x,y):
            a,b,c,d=x
            e,f,g,h=y
            if d:
                f,g=g,f
            return a^e,(b+f)%m,(c+g)%m,d^h
        results.append(test(f'swap-{m}',list(product(range(2),range(m),range(m),range(2))),multiply))
        assert results[-1][2] > 0
    print("Total tests, below cutoff, distinct stabilizers:",tuple(map(sum, zip(*results))))
