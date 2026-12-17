"""Finite checks for Pairs and graph reconstruction. Run with python3 -I."""
from collections import Counter
from functools import lru_cache
from itertools import combinations_with_replacement, permutations, product
from math import comb, factorial, prod

def constants():
    for d in range(48, 5001):
        # Largest admissible a for this d.
        a = d**3 // 512
        assert a < comb(d, 3) and 2*a**3 < comb(d, 10)
        assert 2**(d-14) > 3*a**3 and 2**(d//2-4) > a
        q = 2*a // comb(d, 2)
        assert 2*(d//2) >= 13*(2+3*q)
    # Rational inequalities at the endpoints in the group bound.
    assert 48**2 * 100**48 < 118**48
    assert 37**36 * 18 * 5**36 < (12*21)**36
    assert (3*8*118)*5 < 21*700
    # 2.718 < exp(1) < 2.719 and 4.2*2^(1/20)*exp(1) < 12.
    den = factorial(8)
    num = sum(den//factorial(j) for j in range(9))
    assert 2718*den < num*1000 < (num+1)*1000 < 2719*den
    assert 2*(21*2719)**20 < (12*5000)**20
    assert 36*7**36*1000**35 < 3**36*2718**35
    # log(2) > 2*(1/3+1/(3^3*3)) = 56/81.
    assert 3*1000*81*5 < 8*2718*56
    assert 4**5 > 4*3**5
    print("Lifting bounds for 48 <= d <= 5000 and rational endpoints passed.")

def parts(n, cap):
    if n == 0:
        yield ()
    for j in range(1, min(n, cap)+1):
        for p in parts(n-j, j):
            yield (j,) + p

def coefficient():
    tests = 0
    for q in range(1, 25):
        for r in range(q+1):
            for p in parts(r, r):
                assert prod((2*x-1)**2 for x in p) <= 3**q
                tests += 1
    print("Centered coefficient tests:", tests)

def ordered_pairs():
    # A swap on opposite sides preserves the unsigned pair multiset
    # only if the partners are equal. The ordered difference vector
    # after such a swap must be equal up to global sign by the
    # second moment equation. Test the resulting exceptional colors.
    letters = range(5)
    pairs = list(product(letters, repeat=2))
    for v, b, u, c in product(letters, repeat=4):
        if u != v and u != b:
            old = sorted([sorted((v,b)), sorted((u,c))])
            new = sorted([sorted((u,b)), sorted((v,c))])
            assert old != new or b == c
    def delta(word):
        M = Counter(word)
        return tuple(M[i,j]-M[j,i] for i,j in pairs if i < j)
    tests = 0
    for n in range(2, 5):
        for word in combinations_with_replacement(pairs, n):
            base = delta(word)
            opposite = tuple(-x for x in base)
            for i in range(n):
                for side in (0,1):
                    v, b = word[i][side], word[i][1-side]
                    exceptional = set()
                    for j, pair in enumerate(word):
                        u = pair[1-side]
                        if i == j or u >= v or u == b or pair[side] != b:
                            continue
                        changed = list(word)
                        changed[i] = (u,b) if side == 0 else (b,u)
                        changed[j] = (b,v) if side == 0 else (v,b)
                        if delta(changed) in (base, opposite):
                            exceptional.add(u)
                    assert len(exceptional) <= 1
                    tests += 1
    print("Ordered-pair exceptional-color tests:", tests)

def crossing():
    def moment(c, d):
        return tuple(x*y+u*v for x,u in zip(c,d) for y,v in zip(c,d))
    tests = 0
    for n in range(1, 6):
        rows = [tuple(w.count(x) for x in range(4))
                for w in combinations_with_replacement(range(4),n)]
        for c,d in product(rows, repeat=2):
            old = moment(c,d)
            for v,u in permutations(range(4), 2):
                if not c[v] or not d[u]:
                    continue
                f, g = list(c), list(d)
                f[v] -= 1
                f[u] += 1
                g[v] += 1
                g[u] -= 1
                assert (old == moment(f,g)) == (tuple(f) == d)
                tests += 1
    print("Cross-part swap tests:", tests)

def connected_cards():
    tests = matches = 0
    for a in range(2, 5):
        full = (1 << a)-1
        maps = [tuple(sum(1 << p[i] for i in range(a) if x >> i & 1)
                      for x in range(full+1)) for p in permutations(range(a))]
        @lru_cache(None)
        def canon(word):
            return min(tuple(sorted(p[x] for x in word)) for p in maps)
        def skeleton(word):
            seen = 1
            T = set()
            while seen < full:
                x = next((z for z in word if z & seen and z & ~seen), 0)
                if not x:
                    return None
                T.add(x)
                seen |= x
            return T
        for b in range(3, 9 if a <= 3 else 6):
            decks = {}
            for w in combinations_with_replacement(range(1, full+1), b):
                T = skeleton(w)
                if T is None or canon(w) != w:
                    continue
                assert len(T) <= a-1
                cards = []
                for i,x in enumerate(w):
                    card = w[:i]+w[i+1:]
                    if skeleton(card) is not None:
                        cards.append(canon(card))
                    else:
                        assert w.count(x) == 1 and x in T
                c = len(cards)
                assert c >= b-a+1
                if c < 3:
                    continue
                def moment(word, k):
                    return sum(comb(s,k) for s in Counter(word).values())
                for k in range(2, c+1):
                    assert sum(moment(card,k) for card in cards) == (c-k)*moment(w,k)
                hist = sorted(Counter(w).values())
                assert (max(hist) == c) == (moment(w,2) == comb(c,2))
                deck = tuple(sorted(cards))
                if deck in decks:
                    matches += 1
                    assert decks[deck] == hist
                decks[deck] = hist
                tests += 1
    print("Connected incidence multisets with at least three retained cards:", tests)
    print("Repeated connected decks among these orbit representatives:", matches)

if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions are required.")
    constants()
    coefficient()
    ordered_pairs()
    crossing()
    connected_cards()
