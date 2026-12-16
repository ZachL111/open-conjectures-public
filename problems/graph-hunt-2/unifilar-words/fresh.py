"""Direct enumeration of unifilar paths up to permutation of the states.

This check is independent of the orbit enumeration and uses no budget.
"""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from math import prod

if not __debug__:
    raise RuntimeError('Enable assertions')


def Fvalue(k):
    return F((k - 1)**(k - 1), k**k)


@lru_cache(None)
def exact(w, d):
    path = [0]
    moves = {}

    def branch():
        if len(path) == len(w):
            # The last destination is free if new, forced if already defined.
            pairs = Counter(zip(path, w))
            counts = Counter(path)
            return F(prod(n**n for n in pairs.values()), prod(n**n for n in counts.values()))
        key = (path[-1], w[len(path) - 1])
        if key in moves:
            path.append(moves[key])
            p = branch()
            path.pop()
            return p
        best = F(0)
        for dest in range(min(d, max(path) + 2)):
            moves[key] = dest
            path.append(dest)
            best = max(best, branch())
            path.pop()
            del moves[key]
        return best

    return branch()


def test():
    total = skipped = 0
    for d in range(1, 6):
        for t in range(d):
            for L in range(1, 13):
                w = tuple(range(2, 2+t)) + (0,)*(L-1) + (1,)
                value = exact(w, d)
                expected = Fvalue(1 + (L-1)//(d-t))
                assert value == expected, (d,t,L,value,expected)
                total += 1
                if len(w) > d and value < Fvalue(1 + (len(w)-1)//d):
                    skipped += 1
    print('Fresh-prefix formula', total, 'exact tests including', skipped, 'strictly below envelope')
    from itertools import product
    checked = 0
    for d in (2,3,4):
        for n in range(1,8):
            for w in product((0,1), repeat=n):
                low = exact(w,d-1)
                high = exact(w,d)
                found = exact((2,)+w,d)
                assert low <= found <= max(low,high/4)
                checked += 1
    print('State reservation', checked, 'binary tails with a fresh initial letter')


if __name__ == '__main__':
    test()
