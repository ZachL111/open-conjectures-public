"""Exact checks of finite ingredients. Python 3.9+ with assertions enabled."""
from collections import Counter
from itertools import combinations, product
from fractions import Fraction
from math import comb, log, log2


def b(w, m):
    t = z = 0
    for j, g in enumerate(w):
        t += g
        z += 3**j * pow(2, -t, 3**m)
    return z % (3**m)


def legal(x, w):
    for g in w:
        x, r = divmod((x << g) - 1, 3)
        if r or not x % 3:
            return False
    return True


def pruned_classes(w):
    m = len(w)
    v = b(w, m+1)
    return {(v + s*3**m) % 3**(m+1) for s in (1, 2)}


def finite_words():
    tests = 0
    for n in range(1, 6):
        allwords = list(product(range(1, 4), repeat=n))
        counts = Counter()
        for w in allwords:
            classes = pruned_classes(w)
            assert classes == {x for x in range(3**(n+1)) if legal(x, w)}
            counts.update(classes)
            for i in range(n+1):
                m = 3**(n+1)
                assert (b(w[:i], n+1) + 3**i * pow(2, -sum(w[:i]), m)
                        * b(w[i:], n+1) - b(w, n+1)) % m == 0
            tests += 1
        assert sum(counts.values()) == 2*len(allwords)
        for t in set(counts.values()):
            assert t*sum(c >= t for c in counts.values()) <= 2*len(allwords)
    print("Word, endpoint, concatenation and tail checks:", tests)


def cuts(total_limit, n):
    for c in combinations(range(1, total_limit+1), n):
        yield tuple(y-x for x, y in zip((0,) + c, c))


def costs():
    tests = 0
    for n in range(1, 8):
        for k in range(n, 2*n+1):
            words = list(cuts(k, n))
            assert len(words) == comb(k, n)
            marked = set().union(*(pruned_classes(w) for w in words))
            assert len(marked) <= 2*comb(k, n)
            if n <= 4:
                roots = set(range(1, 3**(n+1))) - set(range(3, 3**(n+1), 3))
                assert marked == {x for x in roots if any(legal(x, w) for w in words)}
            tests += 1
    print("Total cost cutoffs:", tests)
    a = log2(3)
    print("Divergence entropy upper bound (approx.):",
          round((a*log(a)-(a-1)*log(a-1))/log(3), 10))


def padded_and_offset():
    trials = 0
    for n in range(2, 8):
        for w in product(range(1, 4), repeat=n):
            for d in range(1, n+1):
                # Use positive integer costs to check the averaging argument exactly.
                def cost(u):
                    return 1 + sum((i+1)*g for i, g in enumerate(u))
                linear = sum(cost(w[i:i+d]) for i in range(n-d+1))
                cyclic = sum(cost((w+w)[i:i+d]) for i in range(n))
                offsets = [sum(cost(w[i:i+d]) for i in range(j, n-d+1, d))
                           for j in range(d)]
                assert d*min(offsets) <= sum(offsets) == linear <= cyclic
                trials += 1
    print("Offset comparisons:", trials)
    # All costs and entropies in units of log 3 for these finite mixtures.
    examined = 0
    for low in range(7):
        for high in range(7, 22):
            for share in range(1, 11):
                a = Fraction(share, 10)
                hm, hp = Fraction(low, 7), Fraction(high, 7)
                h, R = a*hm + (1-a)*hp, (1-a)*(hp-1)
                q0 = max(Fraction(0), h-1)
                for i in range(6):
                    q = q0 + (R-q0)*Fraction(i, 5)
                    alpha = (q-h+1)/(1-hm)
                    assert 0 <= alpha <= a
                    assert q == h - alpha*hm - (1-alpha)
                    assert alpha*(hm-1) == h-1-q
                    examined += 1
    print("Exact mixture and tail identities:", examined)


if __name__ == '__main__':
    finite_words()
    costs()
    padded_and_offset()
