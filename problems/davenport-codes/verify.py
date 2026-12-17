"""Integer checks for Parity tests and dissociated columns. Python 3.10+."""
from collections import Counter
from itertools import product

if not __debug__:
    raise SystemExit('Keep assertions enabled.')


def balanced(x):
    return (x + 1) % 3 - 1


def dot(v, w):
    return sum(x * y for x, y in zip(v, w))


def projective(t):
    return [x for x in product((0, 1, -1), repeat=t)
            if next((a for a in x if a), 0) == 1]


def parity():
    for k in range(1, 7):
        forms = projective(k)
        assert 2 * len(forms) + 1 == 3**k
        for x in forms:
            assert sum(bool(dot(f, x) % 3) for f in forms) == 3**(k-1)
    print('Ternary simplex parity checked for dimensions 1 through 6')
    for r in range(1001):
        k = 0
        while 3**(k+1) <= 2 * (r + k + 1) + 1:
            k += 1
        d = r+k
        assert 3**k <= 2*d+1 and 3**(k+1) > 2*(d+1)+1
        assert (2**(d+1) <= 2*3**r) == (r >= 4)
    print('One binary factor, first strict improvement at r = 4 (tested through 1000)')


def seven():
    rows = [(-1, -1, 1, 0, 0, 0, 0), (1, -1, 0, 1, 0, 0, 0),
            (0, -1, 0, 0, -1, 1, 0), (4, 1, 1, 1, 1, 1, 1)]

    def image(c):
        return tuple(dot(c, row) % m for row, m in zip(rows, (3, 3, 3, 9)))

    assert len({image(c) for c in product((0, 1), repeat=7)}) == 128
    hits = Counter(image(c) for c in product((0, 1, -1), repeat=7))
    assert len(hits) == 243 and hits[(0,)*4] == 1
    assert all(n % 3 == 1 for n in hits.values())
    print('Seven columns, 128 subset sums, signed representation histogram', sorted(Counter(hits.values()).items()))


T = list(product((0, 1, -1), repeat=3))
L = projective(3)
basis = [L.index(e) for e in [(1, 0, 0), (0, 1, 0), (0, 0, 1)]]
choices = [i for i in range(13) if i not in basis]


def profiles():
    # Each b is determined by its ten nonbasis entries. For x, delete every
    # linear adjustment h on which the lifted equation at x vanishes.
    D = [tuple(balanced(dot(l, x)) for l in L) for x in L]
    masks = [[sum(1 << j for j, h in enumerate(T) if (dot(h, x) + c) % 3)
              for c in range(3)] for x in L]
    answer = set()
    for coeff in product((0, 1, -1), repeat=10):
        b = [0]*13
        for i, z in zip(choices, coeff):
            b[i] = z
        for j, i in enumerate(basis):
            b[i] = balanced(-sum(b[k]*L[k][j] for k in choices))
        active = (1 << 27)-1
        for row, mask in zip(D, masks):
            y = dot(row, b)
            assert y % 3 == 0
            active &= mask[(y//3) % 3]
            if not active:
                break
        for j in range(27):
            if (active >> j) & 1:
                answer.add((tuple(b), T[j]))
    return answer


def matrices():
    for v, w, z in product(T, repeat=3):
        det = (v[0]*(w[1]*z[2]-w[2]*z[1]) +
               v[1]*(w[2]*z[0]-w[0]*z[2]) +
               v[2]*(w[0]*z[1]-w[1]*z[0]))
        if det % 3:
            yield v, w, z


def orbit(b, h):
    loc = {tuple(s*z for z in l): (j, s)
           for j, l in enumerate(L) for s in (1, -1)}
    count = 0
    for matrix in matrices():
        count += 1

        def transform(x):
            return tuple(balanced(dot(x, y)) for y in matrix)

        out = [0]*13
        for l, c in zip(L, b):
            j, s = loc[transform(l)]
            out[j] = s*c
        yield tuple(out), transform(h)
    assert count == 11232


def classify():
    pool = profiles()
    hist = Counter(sum(x != 0 for x in b) for b, _ in pool)
    assert hist == {7: 3744, 10: 3744, 13: 288}
    print('Surviving profiles by support size', sorted(hist.items()))
    # The seven forms z,y,y+z,y-z,x,x+y,x-y-z, with extra digit z.
    b0 = (1, 1, 1, 1, 1, 0, 0, 1, 0, 0, 0, 0, 1)
    seven_pool = {(b, h) for b, h in pool if sum(x != 0 for x in b) == 7}
    assert set(orbit(b0, (0, 0, 1))) == seven_pool
    print('All 3744 support-seven profiles in one GL(3,3) orbit')


if __name__ == '__main__':
    parity()
    assert 8*9397**3-6*9397*10000**2 > 10000**3
    assert 19397**94 > 9**31 * 9397**94
    seven()
    classify()
