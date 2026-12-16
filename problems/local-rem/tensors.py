"""Exact finite tests of the ordered pure p-spin tensor identities.

Run with python3 -I tensors.py (standard library, assertions on).
Coordinates are ordered tuples, including repetitions. With raw row a(x)
equal to x tensor-powered p times, the Gaussian covariance divided by n
is <a(x),a(y)> / n**p. We clear denominators throughout.
"""
from itertools import combinations, product
from math import comb, prod


def spins(n):
    return tuple(product((-1, 1), repeat=n))


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def slot(x, y, p):
    """n**p times the coordinates of the orthogonal-slot projection.

    Use the isometry u -> n**((1-p)/2) u tensor x tensor ... tensor x,
    restricting u to the orthogonal complement of x. Only slot 1 varies.
    """
    n, h = len(x), dot(x, y)
    return tuple(h**(p-1)*(n*b-h*a) for a, b in zip(x, y))


def shell(n, r, p):
    """Sum of raw inner products with one fixed member of shell r."""
    size = comb(n, r)
    h = n-2*r
    terms = [(comb(r, j)*comb(n-r, j), n-4*j)
             for j in range(min(r, n-r)+1)]
    assert sum(a for a, _ in terms) == size
    assert sum(a*d for a, d in terms)*n == size*h*h
    second = sum(a*d*d for a, d in terms)
    if n > 1:
        # Variance of the overlap is (1-rho**2)**2/(n-1).
        assert (second*n*n-size*h**4)*(n-1) == size*(n*n-h*h)**2
    raw = sum(a*d**p for a, d in terms)
    # (numer / denom) is ||mean(v) - rho**p v(x)||**2 / n.
    numer = raw*n**p - size*h**(2*p)
    denom = size*n**(2*p)
    assert 0 <= n*numer <= 4*p*p*denom
    if n > 1:
        # Also test the sharper bound from Taylor expansion of q**p.
        assert (2*(n-1)*n**4*numer
                <= p*(p-1)*(n*n-h*h)**2*denom)
    return raw


def literal(n, p):
    """Use all signed rows. No tensor kernel is used to form the rows."""
    xs = spins(n)
    words = list(product(range(n), repeat=p))
    a = {x: tuple(prod(x[j] for j in word) for word in words) for x in xs}
    assert len(set(a.values())) == 2**(n-(p % 2 == 0))
    block = n**(p-1)
    for x in xs:
        assert a[tuple(-b for b in x)] == tuple((-1)**p*b for b in a[x])
        # The tensor of x with the first slot omitted.
        right = tuple(x[0]*b for b in a[x][:block])
        for y in xs:
            h = dot(x, y)
            # Contract a(y) in the last p-1 slots, then remove the
            # component parallel to x in the remaining first slot.
            c = [dot(a[y][j*block:(j+1)*block], right) for j in range(n)]
            parallel = dot(x, c)
            assert parallel == dot(a[x], a[y]) == h**p
            projection = tuple(n*b-parallel*t for b, t in zip(c, x))
            assert projection == slot(x, y, p)
            assert dot(projection, x) == 0
    # Coordinate sign changes reduce every shell center to all plus.
    for r in range(n+1):
        members = [a[x] for x in xs if x.count(-1) == r]
        assert len(members) == comb(n, r)
        vector = tuple(map(sum, zip(*members)))
        assert sum(vector) == len(members)*(n-2*r)**p
        assert dot(vector, vector) == len(members)*shell(n, r, p)
    return len(xs)**2


def gram_det(gram, inds):
    """Bareiss elimination, with a zero pivot implying dependence (PSD)."""
    a = [[gram[i][j] for j in inds] for i in inds]
    k = len(inds)
    previous = 1
    for i in range(k-1):
        pivot = a[i][i]
        if pivot == 0:
            return 0
        assert pivot > 0
        for j in range(i+1, k):
            for h in range(i+1, k):
                num = pivot*a[j][h] - a[j][i]*a[i][h]
                assert num % previous == 0
                a[j][h] = num // previous
        previous = pivot
    return a[-1][-1] if k else 1


def extensions(n, powers):
    """Exhaust bases and one further row, modulo signs and base order.

    A sign change multiplies the tensor by (-1)**p. Permutations of the
    base and these sign changes preserve all Gram determinants.
    """
    xs = [x for x in spins(n) if x[0] == 1]
    assert len(xs) == 2**(n-1)
    ids = range(len(xs))
    d = [[dot(x, y) for y in xs] for x in xs]
    groups = [list(combinations(ids, k)) for k in range(n+2)]
    spin = {b: gram_det(d, b) for level in groups for b in level}
    # Count the vertices in each spin span, including both signs.
    bases = []
    for level in groups[:-1]:
        for b in level:
            if not spin[b]:
                continue
            more = [tuple(sorted((*b, j))) for j in ids if j not in b]
            in_span = sum(spin[t] == 0 for t in more)
            assert 2*(len(b)+in_span) <= 2**len(b)
            bases.append((b, more))
    count = 0
    for p in powers:
        g = [[h**p for h in row] for row in d]
        volume = {b: gram_det(g, b) for level in groups for b in level}
        for b, more in bases:
            base_det = volume[b]
            assert 1 <= base_det <= n**(p*len(b))
            for t in more:
                joint_det = volume[t]
                # Conditional variance divided by n is the Schur complement
                # joint_det/(n**p * base_det) of the normalized Gram matrix.
                assert joint_det > 0
                assert joint_det*n**(p*(len(b)+1)) >= n**p*base_det
                assert joint_det <= n**p*base_det
                count += 1
    return len(bases), count


def separation(n, p):
    """All ordered triples (center,x,y) up to coordinate signs and order.

    Orient x and y to have overlaps strictly between 0 and 1 with center.
    The four counts of sign pairs determine the orbit after making the
    center all plus. Test the largest admissible epsilon = a/n.
    """
    cases = 0
    center = (1,)*n
    for r in range(1, (n+1)//2):
        x = (-1,)*r + (1,)*(n-r)
        sx = slot(center, x, p)
        for s in range(1, (n+1)//2):
            a = min(n-2*r, n-2*s, 2*r, 2*s)
            assert 0 < 2*a <= n
            for both in range(min(r, s)+1):
                dist = r+s-2*both
                if not dist:
                    continue
                y = ((-1,)*both + (1,)*(r-both) + (-1,)*(s-both)
                     + (1,)*(n-r-s+both))
                sy = slot(center, y, p)
                # At a disagreement, the projected values have opposite
                # signs. At an agreement, they have the same sign.
                diff = sum((v-w)**2 for v, w in zip(sx, sy))
                plus = sum((v+w)**2 for v, w in zip(sx, sy))
                assert diff >= dist*a**(2*p-2)*(n+2*a)**2
                assert plus >= (n-dist)*4*a**(2*p)
                if r == s:
                    assert diff == 4*dist*n*n*(n-2*r)**(2*p-2)
                cases += 1
    return cases


def main():
    if not __debug__:
        raise RuntimeError("Run without -O so assertions are enabled.")
    powers = range(2, 6)
    print("n signed_row_pairs independent_bases extension_tests")
    for n in range(1, 6):
        pairs = sum(literal(n, p) for p in powers)
        bases, tests = extensions(n, powers)
        print(n, pairs, bases, tests)
    checks = 0
    for n in range(1, 65):
        for r in range(n+1):
            for p in range(2, 13):
                shell(n, r, p)
                checks += 1
    print("Shell tests (n=1..64, p=2..12):", checks)
    triples = sum(separation(n, p) for n in range(1, 25) for p in range(2, 9))
    print("Separation orbits (n=1..24, p=2..8):", triples)
    print("Spin tensor checks passed.")


if __name__ == "__main__":
    main()
