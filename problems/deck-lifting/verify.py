"""Finite checks for Alternating sections and reconstruction. Python 3.10+."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, permutations, product
from math import comb, factorial, prod

def constants():
    for L in range(7, 2049):
        # Compute k=ceil(L/log2 L) by integer powers. Use a
        # conservative integer lower bound on the threshold D.
        upper = (L-1).bit_length()
        D = 16 * L**2 // upper
        lo, hi = 0, L
        while hi - lo > 1:
            mid = (lo + hi)//2
            if L**mid >= 2**L:
                hi = mid
            else:
                lo = mid
        k = hi
        assert L**(k-1) < 2**L <= L**k
        assert 4*k <= D and (D//k)**k > 2**L
        assert k >= 3
        r = L*k + 4*L*(k+1)
        assert D - 2 - r > max(8, 2 + L)
        r -= L*4*(k+1)
        assert r == L*k
        assert D > 4*(L+5) and D**2 >= 64*L**3
        assert upper**2 <= 4*L
        assert 6*upper**2 + 350*L <= 3*128*L
        assert 8*2719*16 < 350000
    # exp(1) <= sum_{0..8}1/j! + 1/8!
    d = factorial(8)
    assert 1000 * (sum(d//factorial(j) for j in range(9))+1) < 2719*d
    assert 4**5 > 4 * 3**5  # log2(2/sqrt(3)) > 1/5
    print("Lift radii and numerical bounds for 7 <= L <= 2048 passed.")

def binary_relations():
    """Compare the full kernel of a local linear map with the generated
    kernels of restrictions. Column supports are ordered triples. For
    each J of size two we have two coordinates (one for each order).
    The natural lifts of three-cycles can be composed with independent
    flips on pairs meeting their five-set in the third example.
    """
    n, r, k = 17, 3, 2
    B = r + 4*(k+1)
    def insert(basis, v):
        while v:
            j = v.bit_length() - 1
            if j not in basis:
                basis[j] = v
                return True
            v ^= basis[j]
        return False
    def kernel(data):
        table = {}
        for j, (u, value) in data:
            relation = 1 << j
            while value:
                pivot = value.bit_length() - 1
                if pivot not in table:
                    table[pivot] = value, relation
                    break
                v, z = table[pivot]
                value ^= v
                relation ^= z
            else:
                yield relation
    def edge(a,b):
        return 1 << (a*n+b)
    patterns = (
        lambda a,b,c: edge(a,b) ^ edge(b,c),
        lambda a,b,c: edge(a,b) ^ edge(b,c) ^ edge(c,a),
        lambda a,b,c: edge(a,b) ^ edge(b,a) ^ edge(c,b) ^ edge(b,c),
    )
    for pattern in patterns:
        cols = [(frozenset(t), pattern(*t)) for t in permutations(range(n), r)]
        dim = sum(1 for _ in kernel(enumerate(cols)))
        generated = {}
        for size, U in enumerate(combinations(range(n), B), 1):
            Y = frozenset(U)
            sub = ((j,col) for j,col in enumerate(cols) if col[0] <= Y)
            for v in kernel(sub):
                insert(generated, v)
            if len(generated) == dim:
                break
        assert len(generated) == dim
        print("Binary relation example: generators, kernel dimension,"
              " sufficient 15-subsets:", len(cols), dim, size)

def bundles():
    """Full scan of three ordered bundles of size three, four groups
    on coordinates. Test the exception rule and inverse transports."""
    indices = range(3)
    words = list(product(indices, repeat=3))
    S3 = tuple(permutations(indices))
    def act(g,x):
        return tuple(x[g.index(j)] for j in indices)
    def compose(g,h):
        return tuple(g[h[i]] for i in indices)
    def inv(g):
        return tuple(g.index(i) for i in indices)
    for F in ((S3[0],), (S3[0], S3[1]), (S3[0], S3[3], S3[4]), S3):
        W = [g for g in S3 if all(compose(compose(g,f), inv(g)) in F for f in F)]
        assert all(compose(g,h) in F for g in F for h in F)
        canon = {w:min(act(f,w) for f in F) for w in words}
        trans = {(g,w):canon[act(g,w)] for g in W for w in words}
        hist = {w:tuple(sorted(w)) for w in words}
        tested = valid = 0
        for b,c,d in product(words, repeat=3):
            h = hist[b]
            block = [b,c,d]
            at = {}
            for w in block:
                at.setdefault(hist[w], []).append(w)
            def vector(g,j):
                return sorted(trans[g,w] for w in at[j])
            fixing = W
            anchors = []
            for j in at:
                if j == h:
                    continue
                nxt = [g for g in fixing if vector(g,j) == vector(S3[0],j)]
                if len(nxt) < len(fixing):
                    anchors.append(j)
                    fixing = nxt
            assert 2*len(anchors) <= 9
            for i,l in product(indices, repeat=2):
                v,u = b[i],c[l]
                if u in b or u >= v:
                    continue
                bp,cp = list(b), list(c)
                bp[i],cp[l] = u,v
                bp,cp = tuple(bp),tuple(cp)
                hp = hist[bp]
                if hp in anchors:
                    continue
                tested += 1
                if hist[c] != hp:
                    assert sorted((h,hist[c])) != sorted((hp,hist[cp]))
                    continue
                new = sorted(canon[w] for w in (bp,cp,d) if hist[w] == hp)
                if not any(new == vector(g,hp) for g in fixing):
                    continue
                valid += 1
                assert any(act(f,c)==bp and act(inv(f),b)==cp for f in F)
        print("Bundle checks: |F|, nonexcluded, realized:",len(F),tested,valid)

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
    bundles()
    binary_relations()
    crossing()
    connected_cards()
