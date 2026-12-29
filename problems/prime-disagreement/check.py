"""Finite checks only. Python 3.9+, standard library. No network or files needed."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from math import factorial, isqrt
from sys import flags

if flags.optimize:
    raise SystemExit("Run without -O to keep assertions enabled.")


def primes(n):
    mask = bytearray(b'\1') * (n + 1)
    mask[0:2] = b'\0\0'
    for d in range(2, isqrt(n) + 1):
        if mask[d]:
            mask[d*d::d] = bytes((n - d*d)//d + 1)
    return {i for i in range(n+1) if mask[i]}


def excluded(n):
    """Full enlarged exclusion list, with all integer bases and both signs."""
    avoid = set(range(24))
    a = 1
    while 2**a <= n + 1:
        avoid.update((2**a - 1, 2**a + 1))
        a += 1
    for u in range(2, isqrt(2*n+1) + 2):
        t = u*u
        while t <= 2*n+1:
            if t % 2:
                avoid.update(((t-1)//2, (t+1)//2))
            t *= u
        t = u**3
        while t-1 <= n*(u+1):
            for top, bot in product((t-1, t+1), (u-1, u+1)):
                if top % bot == 0:
                    avoid.add(top//bot)
            t *= u
    return avoid


def derangements(n):
    a, b = 1, 0
    for j in range(2, n+1):
        a, b = b, (j-1)*(a+b)
    return b if n else a


def parity_check():
    for n in range(5, 10):
        counts = Counter()
        for g in permutations(range(n)):
            inv = sum(x > y for i, x in enumerate(g) for y in g[i+1:])
            fixed = sum(i == x for i, x in enumerate(g))
            counts[(-1)**inv, fixed] += 1
        for sign, fixed in product((1, -1), range(3)):
            j = n - fixed
            signed = (-1)**(j-1)*(j-1)
            atom = F(derangements(j) + sign*signed, factorial(j)*factorial(fixed))
            assert F(2*counts[sign, fixed], factorial(n)) == atom
    print("Even and odd fixed-point counts checked directly on S5 through S9.")


def projective_matrices(p):
    """Unique representatives by scaling the first nonzero entry to 1."""
    for b, c, d in product(range(p), repeat=3):
        if (d-b*c) % p:
            yield 1, b, c, d
    for c in range(1, p):
        for d in range(p):
            yield 0, 1, c, d


def pgl(p):
    """Count fixed points directly on the projective line, including infinity."""
    sq = {i*i % p for i in range(1, p)}
    hist = {True: Counter(), False: Counter()}
    for a,b,c,d in projective_matrices(p):
        J = int(c == 0)
        J += sum((a*x+b-x*(c*x+d)) % p == 0 for x in range(p))
        hist[(a*d-b*c) % p in sq][J-1] += 1
    size = p*(p*p-1)//2
    assert all(sum(h.values()) == size for h in hist.values())
    pos = {v: F(x,size) for v,x in hist[True].items()}
    neg = {v: F(x,size) for v,x in hist[False].items()}
    assert pos == {p: F(1,size), 0: F(2,p), 1: F(p-3,2*(p-1)), -1: F(p-1,2*(p+1))}
    assert neg == {1:F(1,2), -1:F(1,2)}
    # The fiber product consists of two disjoint Cartesian squares.
    pairs = 2*size*size
    matches = sum(m*m for h in hist.values() for m in h.values())
    exact = F(pairs-matches, pairs)
    s = sum(v*v for v in pos.values())
    assert exact == F(3,4)-s/2 and F(43,100) < s < F(1,2)
    print(f"PGL2({p}) has {2*size} elements. Linked-coset trace disagreement {exact}.")
    return exact


def sl_matrices(q):
    """All determinant-one matrices, with either a or b invertible."""
    for a in range(1, q):
        inv = pow(a, -1, q)
        for b,c in product(range(q), repeat=2):
            yield a,b,c,((1+b*c)*inv) % q
    for b in range(1, q):
        c = (-pow(b, -1, q)) % q
        for d in range(q):
            yield 0,b,c,d


def check_torus(q, traces, counts):
    """Use Cayley-Hamilton to test A^p = ±I for every trace on the zero torus."""
    p = (q - 1)//2 if q % 4 == 3 else (q + 1)//2
    assert p in primes(p) and p > 3
    for t in traces:
        # Represent A^j by a A + b I. All matrices here have determinant 1.
        a, b = 0, 1
        for j in range(1, p+1):
            a, b = (t*a + b) % q, -a % q
            if j < p:
                assert a
        assert a == 0 and b in (1,q-1)
    assert len(traces) == p-1
    zero = counts['split' if q % 4 == 3 else 'nonsplit']
    size = q*(q*q-1)
    assert F(zero, size) == F(p-1, 2*p)
    # Multiplication by a p-th root translates the p regular eigenvalue labels.
    for i in range(1,p):
        for shift in range(p):
            assert len({(shift+i*j) % p for j in range(p)}) == p
    # On the other elements the trace is nonzero, so each nonidentity twist differs.
    second = F((size-zero)*(p-1), size*p)
    assert second == F(p*p-1, 2*p*p)
    if p == 29:
        assert second == F(420,841)
    m = 1-F(zero, size)
    for k in range(1,3*p+2):
        same = m*F(k-1,k)
        different = same + F(2,q*k)
        assert (same < F(1,2)) == (k <= p)
        assert (different < F(1,2)) == (k < p+1-F(4*p,q))
    print(f"p={p}, q={q}: {zero} zero-torus lifts have projective order {p}. "
          f"Second polynomial rate {second}.")


def check_affine(p):
    """Count affine maps without fixed points, by checking each translation."""
    count = failed = 0
    for a,b,c,d in sl_matrices(p):
        # Fixed points for translation w exist iff w is in the image of I-l.
        possible = {(((1-a)*x-b*y) % p, ((1-d)*y-c*x) % p)
                    for x,y in product(range(p), repeat=2)}
        count += p*p
        failed += p*p - len(possible)
    z = F(failed,count)
    assert z == F(p*p-p+1,p**3)
    print(f"SL2({p}) acting affinely: {count} maps. Fraction without fixed points {z}.")


def check_types(q):
    sq = {x*x % q for x in range(1,q)}
    counts = Counter()
    traces = set()
    for a,b,c,d in sl_matrices(q):
        t = (a+d) % q
        disc = (t*t-4) % q
        if not disc:
            tag = "central" if b == c == 0 and a == d else "unipotent up to sign"
        else:
            tag = "split" if disc in sq else "nonsplit"
        counts[tag] += 1
        if tag == ('split' if q % 4 == 3 else 'nonsplit'):
            traces.add(t)
        counts["eigenvalue one"] += int(t == 2)
    size = q*(q*q-1)
    assert counts["central"] == 2
    assert counts["eigenvalue one"] == q*q
    assert F(counts["unipotent up to sign"],size) == F(2,q)
    assert F(counts["split"],size) == F(q-3,2*(q-1))
    assert F(counts["nonsplit"],size) == F(q-1,2*(q+1))
    assert sum(counts.values())-counts["eigenvalue one"] == size
    if q in (59,73):
        check_torus(q, traces, counts)
    print(f"SL2({q}) checked {size} matrices. Noncentral repeated-root fraction {F(2,q)}.")


def main():
    bound = 100000
    ps = primes(2*bound+1)
    low = {p for p in ps if p <= bound}
    ex = excluded(bound) & low
    near = {p for p in low-ex if 2*p+1 in ps or 2*p-1 in ps}
    empty = low-ex-near
    assert all(not (2*p+1 in ps and 2*p-1 in ps) for p in low-ex)
    assert {29,37} <= near and {47,59} <= empty
    assert sorted(p for p in ex if 23 < p < 200) == [31,41,43,61,73,113,127,157,181]
    print(f"Through {bound} there are {len(low)} primes, {len(ex)} excluded, "
          f"{len(near)} with one neighbor and {len(empty)} with none among those retained.")
    parity_check()
    for p in (29,37,47,59,71):
        nt = pgl(p)
        a = (1-F(derangements(p)+p-1, factorial(p)))/2
        assert F(31,100) < a < F(1,3) and nt > F(1,2)
        assert F(2,3)*(1-F(1,p)) > nt
        if p in empty:
            print(f"p={p}  trace {float(a):.9f}  polynomial 0.5  nontwist {float(nt):.9f}")
        else:
            q, = ps & {2*p-1,2*p+1}
            print(f"p={p}  all three candidate constants {F(2,q)}")
    for q in (29,47,59,73):
        check_types(q)
    for p in (5,7,11):
        check_affine(p)
    print("All finite checks passed. No classification or automorphic hypothesis was tested.")


if __name__ == "__main__":
    main()

