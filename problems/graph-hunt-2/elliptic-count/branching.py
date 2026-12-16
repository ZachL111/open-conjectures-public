"""Check the two degree-list corollaries on labeled trees through order 8."""
from collections import Counter
from functools import lru_cache
from itertools import product
from check import decode, less, pair_rule, score


@lru_cache(None)
def target(n, cap, branches):
    # branches=None asks only for a cap on maximum degree.
    degrees = [1]*n
    if branches is not None:
        degrees[:branches] = [3]*branches
    remaining = 2*n-2-sum(degrees)
    for i in range(n):
        limit = cap if branches is None or i<branches else 2
        increment = min(remaining, limit-degrees[i])
        assert increment >= 0
        degrees[i] += increment
        remaining -= increment
    assert remaining == 0
    parents = [degrees[0]]+[d for d in degrees for _ in range(d-1)]
    return degrees, score(Counter(zip(parents, degrees[1:])))


def verify(n):
    targets, attained = set(), set()
    count = 0
    for code in product(range(n), repeat=n-2):
        degree, edges = decode(code,n)
        delta = max(degree)
        branch = sum(d >= 3 for d in degree)
        value = score(Counter((degree[x],degree[y]) for x,y in edges))
        sorted_list = sorted(degree,reverse=True)
        ordered = pair_rule(degree,edges)
        for cap, b in [(delta, None)]+[(c,branch) for c in range(max(3,delta),n)]:
            targets.add((cap,b))
            seq, maximum = target(n, cap, b)
            if ordered and seq==sorted_list:
                assert value == maximum
                attained.add((cap,b))
            else:
                assert less(value,maximum)
            count += 1
    assert targets==attained
    print(n,len(targets),count)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    print("n classes tree_comparisons")
    for n in range(3,9):
        verify(n)
