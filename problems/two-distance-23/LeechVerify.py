"""Finite checks for Sections 10 and 11.

Run with Python 3.9 or later, assertions enabled, and a C++17 compiler
named c++. The only Python imports outside the standard library are the
two local verification files. No floating point operations are needed.
"""
from collections import Counter
from fractions import Fraction
from functools import lru_cache, reduce
from io import StringIO
from itertools import combinations
from operator import xor
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

from ShellCheck import popcount, M, Y, full, support
from LayerCheck import H, N, W, neg, pos, u

HERE = Path(__file__).resolve().parent


def dot(v, w):
    """Twice the scalar product, using lists of signed labels."""
    return sum(a*b*M[i][j] for i, a in v for j, b in w)


def active(v):
    return reduce(xor, (Y[i] for i, _ in v))


def rep(i):
    return ((i, 1 if u[i] > 0 else -1),)


def peaks(v):
    return (1 << v[0][0]) | (1 << v[1][0])


def outer():
    """All possible other points of D, with their signed high intersections."""
    for i, j, k in combinations(range(276), 3):
        if M[i][j]*M[i][k]*M[j][k] < 0:
            continue
        for a, b, c in ((i, j, k), (i, k, j), (j, k, i)):
            z = u[a] + M[a][b]*u[b] - M[a][c]*u[c]
            if abs(z) not in (7, 9):
                continue
            s = 1 if z > 0 else -1
            v = ((a, s), (b, s*M[a][b]), (c, -s*M[a][c]))
            p, q, r = [pos(idx, sign) for idx, sign in v]
            high = (full ^ ((p ^ q) | (p ^ r))) | peaks(v) | (1 << c)
            signs = ((p & q) | (p & r) | (q & r)) ^ (1 << c)
            yield H & high & (signs ^ neg), v


OUTER = tuple(outer())
assert len(OUTER) == 119049
WITNESS = ((0, 1), (1, 1), (2, -1))


def middle(required):
    """Points of B compatible with the witness and the required labels.

    Returning duplicate candidates makes no difference. Each such point
    will be tested solely for existence.
    """
    for i, j, k in combinations(range(276), 3):
        if M[i][j]*M[i][k]*M[j][k] > 0:
            continue
        z = u[i] - M[i][j]*u[j] - M[i][k]*u[k]
        if abs(z) not in (5, 7):
            continue
        s = 1 if z > 0 else -1
        b = ((i, s), (j, -s*M[i][j]), (k, -s*M[i][k]))
        if all(dot(b, rep(a)) in (1, 3) for a in support(required)):
            yield b


# Two permutations of W in increasing label order. Their action on
# all 276 lines, fixing the oriented witness triple, is checked below.
GENERATORS = (
    (10,20,28,3,18,31,19,15,9,8,0,22,12,23,27,7,29,17,4,6,1,25,11,13,24,21,30,14,
     2,16,26,5,45,33,55,47,54,48,39,38,42,41,40,43,44,32,52,35,37,50,49,53,46,51,36,34),
    (33,30,11,1,55,0,3,31,2,6,32,50,8,4,54,17,20,47,37,27,18,7,36,26,34,40,5,51,
     35,21,41,49,42,46,23,53,39,16,14,43,9,25,52,22,48,15,24,10,19,38,28,13,45,12,29,44),
)


def group():
    labels = list(support(W))
    original = [0, 1, 2] + labels
    gram = [[dot(rep(i), rep(j)) for j in range(276)] for i in range(276)]
    key = {tuple(row[i] for i in original): j for j, row in enumerate(gram)}
    assert len(key) == 276
    for g in GENERATORS:
        assert sorted(g) == list(range(56))
        image = [0, 1, 2] + [labels[i] for i in g]
        inverse = [key[tuple(row[i] for i in image)] for row in gram]
        assert sorted(inverse) == list(range(276))
        assert [inverse[i] for i in image] == original
        assert all(gram[i][j] == gram[inverse[i]][inverse[j]]
                   for i in range(276) for j in range(276))
    permutations = [tuple(range(56))]
    known = set(permutations)
    for p in permutations:
        for g in GENERATORS:
            q = tuple(p[i] for i in g)
            if q not in known:
                known.add(q)
                permutations.append(q)
    assert len(permutations) == 40320
    return permutations


def representatives():
    # Send one complete subgroup and the two families of eligibility
    # sets to LayerOrbit.cc. Its reduction is closed under taking subsets.
    marked = []
    unmarked = []
    for h, v in OUTER:
        if h & peaks(v) & 1:
            unmarked.append(h & ~peaks(v))
            if h & 2:
                marked.append(h)
    assert (len(marked), len(unmarked)) == (6657, 12194)
    perms = group()
    natural = list(support(W))
    a = natural[0]
    b = next(support(N[a]))
    c = next(support(W & ~N[a] & ~(1 << a)))
    seq = [a, b, c] + [t for t in natural if t not in (a, b, c)]
    idx = [natural.index(i) for i in seq]
    back = [seq.index(i) for i in natural]
    stream = StringIO()
    print(len(perms), len(marked), len(unmarked), file=stream)
    print(*seq, file=stream)
    for p in perms:
        print(*(back[p[i]] for i in idx), file=stream)
    for h in marked + unmarked:
        print(sum(((h >> t) & 1) << i for i, t in enumerate(seq)), file=stream)
    with TemporaryDirectory(dir=HERE) as tmp:
        exe = Path(tmp) / 'orbit'
        run(['c++', '-O3', '-std=c++17', str(HERE/'LayerOrbit.cc'), '-o', str(exe)], check=True)
        result = run([str(exe)], input=stream.getvalue(), capture_output=True,
                     text=True, check=True)
    print(result.stderr, end='', flush=True)
    for line in result.stdout.splitlines():
        m, *labels = map(int, line.split())
        assert m in (0, 1) and len(set(labels)) == len(labels) == 9
        assert all(W >> i & 1 for i in labels)
        yield bool(m), 1 + 2*m + sum(1 << i for i in labels)


@lru_cache(None)
def eligible(j):
    # Packed bitset of candidate indices for which label j is high.
    a = bytearray((len(OUTER)+7)//8)
    for i, (h, v) in enumerate(OUTER):
        if h >> j & 1:
            a[i >> 3] |= 1 << (i & 7)
    return int.from_bytes(a, 'little')


def options(marked, required):
    # Forced reserve is a list of alternatives from which at least
    # eight must be chosen. The remaining options need not be chosen.
    reserve, extra = [], []
    candidates = reduce(int.__and__, (eligible(i) for i in support(required)))
    for i in support(candidates):
        h, v = OUTER[i]
        if peaks(v) & 1:
            if marked or not peaks(v) & (required ^ 1):
                reserve.append(v)
        else:
            extra.append(v)
    assert len(reserve) >= 8
    extra.extend(rep(i) for i in support(W & ~required))
    while True:
        new = [v for v in reserve if sum(dot(v, w) in (7, 9) for w in reserve) >= 7]
        if len(new) < 8:
            return [], []
        if len(new) == len(reserve):
            break
        reserve = new

    def compatible(v, w):
        if len(v) == 3:
            return dot(v, w) in (7, 9)
        return dot(v, w) in ((3, 5) if marked else (3,))

    extra = [v for v in extra if sum(compatible(v, w) for w in reserve) >= 8]
    return reserve, extra


# Binary quadratic columns packed by upper triangles.
MONOMIALS = [(i, j) for i in range(23) for j in range(i, 23)]


def column(y):
    x = 1 + 2*y
    return sum(((x >> i) & (x >> j) & 1) << k for k, (i, j) in enumerate(MONOMIALS))


def elimination(vectors):
    pivots, kernel = {}, []
    for i, v in enumerate(vectors):
        h, p = column(active(v)), 1 << i
        while h:
            j = h.bit_length()-1
            if j not in pivots:
                pivots[j] = h, p
                break
            a, b = pivots[j]
            h ^= a
            p ^= b
        if not h:
            kernel.append(p)
    order = sorted(pivots, reverse=True)

    def reduce_column(z):
        h = 0
        for k in order:
            if z >> k & 1:
                a, b = pivots[k]
                z ^= a
                h ^= b
        return z, h
    return pivots, kernel, reduce_column


# Truth tables on the low 11 variables. Bit i evaluates at assignment i.
BASE = [(1 << 2048)-1] + [
    sum(1 << i for i in range(2048) if (i >> j) & 1) for j in range(11)]
TRUTH = [0]
for block in BASE:
    TRUTH += [t ^ block for t in TRUTH]
PREVIOUS = [(i.bit_length()-1, i ^ (1 << (i.bit_length()-1))) for i in range(1, 2048)]


def virtual_points(z, columns):
    """All y for which the reduced quadratic column equals z."""
    alive = {i: BASE[0] for i in range(2048)}
    for k in support(reduce(int.__or__, columns, z)):
        low = BASE[0] if z >> k & 1 else 0
        linear, quad = [0]*11, [0]*11
        for v, (i, j) in zip(columns, MONOMIALS):
            if not v >> k & 1:
                continue
            if j < 12:
                low ^= BASE[i] & BASE[j]
            elif i < 12:
                linear[j-12] ^= 1 << i
            elif i == j:
                linear[j-12] ^= 1
            else:
                quad[j-12] ^= 1 << (i-12)
        # Fixing the high variables changes the low polynomial only
        # by an affine function. Build its coefficient masks recursively.
        affine = [0]
        for i, a in PREVIOUS:
            affine.append(affine[a] ^ linear[i] ^ (popcount((quad[i] & a)) & 1))
        alive = {i: r for i, t in alive.items()
                 if (r := t & ~(low ^ TRUTH[affine[i]]))}
        if not alive:
            return []
    return [2048*i + j for i, t in alive.items() for j in support(t)]


def conflicts(vectors):
    masks = [0]*len(vectors)
    for i, x in enumerate(vectors):
        for j in range(i):
            y = vectors[j]
            # The possible doubled products are {-1,1}, {3,5}, {7,9}.
            lo = 4*((len(x) == 3)+(len(y) == 3))-1
            if dot(x, y) not in (lo, lo+2):
                masks[i] |= 1 << j
                masks[j] |= 1 << i
    return masks


def set_zero(t, kernel, mask):
    """Intersect t + span(kernel) with equations x_i=0 on mask."""
    for i in support(mask & reduce(int.__or__, kernel, t)):
        for j, h in enumerate(kernel):
            if h >> i & 1:
                kernel = [v ^ h if v >> i & 1 else v
                          for a, v in enumerate(kernel) if a != j]
                if t >> i & 1:
                    t ^= h
                break
        else:
            if t >> i & 1:
                return None, None
    return t, kernel


def combinations_of(t, kernel):
    if not kernel:
        yield t
        return
    for x in combinations_of(t, kernel[1:]):
        yield x
        yield x ^ kernel[0]


def compatible_solutions(t, kernel, bad, order):
    variable = reduce(int.__or__, kernel, 0)
    possible = t | variable
    fixed_conflicts = reduce(int.__or__, (bad[i] for i in support(t & ~variable)), 0)
    if fixed_conflicts & possible:
        a, b = set_zero(t, kernel, fixed_conflicts)
        if a is not None:
            yield from compatible_solutions(a, b, bad, order)
        return
    for i in order:
        if (variable >> i & 1) and bad[i] & possible:
            flag = 1 << i
            for value in (0, flag):
                # Flip the required bit if setting it to one, then force
                # all incompatible vertices to zero in that branch.
                mask = flag | (bad[i] if value else 0)
                a, b = set_zero(t ^ value, kernel, mask)
                if a is not None:
                    yield from compatible_solutions(a ^ value, b, bad, order)
            return
    yield from combinations_of(t, kernel)


def check_shell(required, reserve, extra, stats):
    vectors = reserve + extra
    fixed = [rep(i) for i in support(required)] + [WITNESS]
    start = reduce(xor, (column(active(v)) for v in fixed))
    pivots, kernel, red = elimination(vectors)
    rhs = red(start)[0]
    basis = [red(1 << k)[0] if k in pivots else 1 << k for k in range(276)]
    goals = [column(y) for y in virtual_points(rhs, basis)]
    if not rhs:
        goals.append(0)
    if not goals:
        return
    stats['binary candidates'] += 1
    bad = conflicts(vectors)
    order = sorted(range(len(vectors)), key=lambda i: -popcount(bad[i]))
    reserved = (1 << len(reserve))-1
    survived = []
    for goal in goals:
        rem, t = red(start ^ goal)
        assert rem == 0
        for x in compatible_solutions(t, kernel, bad, order):
            assert all(not bad[i] & x for i in support(x))
            if popcount((x & reserved)) < 8:
                continue
            if (popcount(x)+len(fixed)) % 4 != int(goal != 0):
                continue
            assert start ^ reduce(xor, (column(active(vectors[i])) for i in support(x))) == goal
            survived.append(x)
    if not survived:
        return
    stats['surviving representatives'] += 1
    stats['surviving shell choices'] += len(survived)
    assert all(popcount(x)+len(fixed) == 97 for x in survived)
    # Any completion needs 180 points in B. In fact there is no first one.
    for b in middle(required):
        possible = sum(int(dot(y, b) in ((1, 3) if len(y) == 1 else (5, 7))) << i
                       for i, y in enumerate(vectors))
        assert all(x & possible != x for x in survived)


def check_degree():
    counts, stats = Counter(), Counter()
    for marked, required in representatives():
        counts[marked] += 1
        reserve, extra = options(marked, required)
        if reserve:
            check_shell(required, reserve, extra, stats)
    assert counts == {True: 1517, False: 2077}
    assert stats == {'binary candidates': 18, 'surviving representatives': 1,
                     'surviving shell choices': 85}
    print(dict(stats))
    print('No surviving shell admits a point of B')


def check_width_three():
    # Orient all labels toward r_0. The negative graph on the remaining
    # labels is the McLaughlin graph. Fix the first two leaves 1,2.
    minus = [sum(int(x*M[0][i]*M[0][j] < 0) << j for j, x in enumerate(row))
             for i, row in enumerate(M)]
    assert not (minus[1] & 4)
    initial = minus[1] & ~minus[2]
    choices = full & ~(7 | minus[1] | minus[2])
    assert popcount(initial) == 56 and popcount(choices) == 105
    for i in support(choices):
        smaller = initial & ~minus[i]
        assert popcount(smaller) == 32
        for j in support(choices & ~minus[i]):
            if j != i:
                assert popcount((smaller & ~minus[j])) == 20
    print('Further compatible leaf counts 32 and 20 verified')


def row(a, b, c, d):
    n = a+b+c+d
    assert n == 277
    t = b+2*c+3*d
    v = b+4*c+9*d-Fraction(t*t, n)
    assert v > 0
    residual = a+d-Fraction((a+d)**2, n)-(3*d-Fraction((a+d)*t, n))**2/v
    assert residual >= 0
    if d == 0:
        kst = min((a*(a-1)+i*(i+1)*c)//(2*i) for i in range(1, 20))
        edge_bound = min((9 if a >= 10 else 37)*a, kst)
    else:
        upper = {1: 36, 2: 72, 3: 96, 4: 80}.get(d, b)
        edge_bound = min(c, 37-d) + min(upper, b+int(d == 2))
    gap = a*c+b*d+6*a*d
    slack = (868600-22160*v+143*v*v+31*gap
             -3350*min(9, residual)-100*edge_bound)
    assert slack > 0
    return slack


def check_global():
    n = 277
    values = []
    for a in range(n//2+1):
        for c in range(a, n-a+1):
            if 22 <= a+c <= n-22 and (a+c) % 4 in (0, 1):
                values.append(row(a, n-a-c, c, 0))
    for d in range(1, 11):
        for c in range(n-d):
            if 22 <= 1+c <= n-22 and (1+c) % 4 in (0, 1):
                values.append(row(1, n-d-c-1, c, d))

    def difference(t):
        t = Fraction(t)
        s = (5-t)/2
        long = (n*(1-t)+4)*n/4
        short = n*(n-1)//2-long
        second = Fraction(3, 2)*(n*(n+24)-n*n*t*t)+3*n*n*s*s
        return (868600*276-22160*30*n*s+143*second+31*(2*short+12*long)
                -3350*9*253-200*short)

    assert all(4*difference(t) == -21291-32916741*t*t for t in (-1, 0, 1))
    print(len(values), 'layer tuples, minimum slack', min(values))
    print('Four times the summed upper bound is -21291 - 32916741 t^2')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    check_width_three()
    check_global()
    check_degree()
