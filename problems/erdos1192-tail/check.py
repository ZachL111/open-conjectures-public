"""Exact checks for Weak quadratic tails and peak sizes for thin additive bases.

Run with python3 -IB check.py. All count comparisons use integers.
"""
from collections import Counter
from itertools import combinations_with_replacement, product

if not __debug__:
    raise RuntimeError("Run without -O.")


def lifts(n, b, slope, shift, p=7):
    w = (1, slope, slope**2)
    return [tuple(x+n*((y+t*z) % p) for x, y, z in zip(b, shift, w))
            for t in range(p)]


def add3(a, b, c, n):
    return ((a[0]+b[0]+c[0]) % n, (a[1]+b[1]+c[1]) % n,
            (a[2]+b[2]+c[2]) % n)


def seed_repeats():
    p = 7
    lines = [lifts(1, (0, 0, 0), a, (a+1, 2-a, a*a+3)) for a in (0, 3, 5)]
    hist, rep = {}, {}
    for tau in product(range(3), repeat=3):
        hist[tau], rep[tau] = Counter(), Counter()
        for par in product(range(p), repeat=3):
            g = add3(*(lines[a][b] for a, b in zip(tau, par)), p)
            hist[tau][g] += 1
            if len(set(zip(tau, par))) < 3:
                rep[tau][g] += 1
        h = len(set(tau))
        expected = [None, 3*p*p-2*p, p*p, 0][h]
        assert rep[tau].total() == expected
    # For mismatched multisets, a single nonzero translation coefficient
    # moves every fixed difference past zero exactly once.
    same, other = 0, 0
    for t, u in product(hist, repeat=2):
        if sorted(t) == sorted(u):
            h = len(set(t))
            actual = sum(v*hist[u][k] for k, v in rep[t].items())
            assert actual == rep[t].total()*p**(3-h)
            same += actual
        else:
            delta = next(t.count(i)-u.count(i) for i in range(3)
                         if t.count(i) != u.count(i))
            assert sorted((delta*x) % p for x in range(p)) == list(range(p))
            assert hist[u].total() == p**3
            other += rep[t].total()
    print("Repeated-index lifts, expected matching and other counts", same, other)
    return lines


def third_moments(labels, d):
    # All parent sums and carries in this local model are zero. For each
    # qualifying group the line span is fixed. Thus the indicators at
    # zero depend only on translations modulo this common span.
    p, b = 7, 7**d
    m = len(labels)
    assert set(labels) == set(range(3-d))
    groups = Counter(tuple(t.count(i) for i in range(m))
                     for t in product(range(m), repeat=3)
                     if len(set(labels[i] for i in t)) == 3-d)
    assert all(sum(v) == 3 and weight <= 6 for v, weight in groups.items())
    # Precompute each dot product over the scalar field. For d=2
    # intersect the two sets of flags from the independent coordinates.
    masks = Counter()
    for z in product(range(p), repeat=m):
        masks[sum(1 << i for i, v in enumerate(groups)
                  if sum(x*y for x, y in zip(v, z)) % p == 0)] += 1
    joint = Counter()
    if d == 1:
        joint = masks
    else:
        assert d == 2
        for (u, a), (v, c) in product(masks.items(), repeat=2):
            joint[u & v] += a*c
    total = b**m
    assert joint.total() == total
    seq = list(groups)
    dep = 0
    # Verify the exact three-event intersection counts from ranks.
    for inds in combinations_with_replacement(range(len(seq)), 3):
        a, c, e = (seq[i] for i in inds)
        if a == e:
            rank = 1
        else:
            rank = 2
            for i, j, k in product(range(m), repeat=3):
                det = (a[i]*(c[j]*e[k]-c[k]*e[j])
                       + a[j]*(c[k]*e[i]-c[i]*e[k])
                       + a[k]*(c[i]*e[j]-c[j]*e[i]))
                if det % p:
                    rank = 3
                    break
            if rank == 2 and len(set(inds)) == 3:
                dep += 1
        mask = sum(1 << i for i in set(inds))
        hits = sum(n for u, n in joint.items() if u & mask == mask)
        assert hits*b**rank == total
    # Prefixes give both sides of the cutoff H=b in the d=1 test.
    H = squares = 0
    vals = Counter()
    for i, weight in enumerate(groups.values()):
        H += weight
        squares += weight**2
        for u in joint:
            if u & (1 << i):
                vals[u] += b * weight
        assert sum(vals[u]*n for u, n in joint.items()) == total*H
        var = sum((vals[u]-H)**2*n for u, n in joint.items())
        assert var == (b-1)*squares*total
        third = sum(vals[u]**3*n for u, n in joint.items())
        assert third <= total*(H**3 + 108*b*H**2 + 36*b*b*H)
    print("Deficiency, quotient shifts, multisets, dependent triples, H",
          d, total, len(seq), dep, H)


def second_lift(lines):
    p, N = 7, 49
    old = sum(lines, [])
    children, labels = [], []
    for i, palette in enumerate(((0, 1, 2), (3, 4), (5, 6))):
        for j, b in enumerate(lines[i]):
            labels.append(palette[j % len(palette)])
            shift = (j*j+i, i*j+j+1, j**3+i*i)
            children.append(lifts(p, b, labels[-1], shift))
    h = [Counter() for _ in range(3)]
    y = [Counter() for _ in range(3)]
    for t in product(range(len(old)), repeat=3):
        d = 3-len(set(labels[i] for i in t))
        h[d][add3(*(old[i] for i in t), p)] += 1
        y[d].update(add3(x, w, z, N)
                    for x, w, z in product(*(children[i] for i in t)))
    assert len(y[0]) == N**3
    for d in range(3):
        fibers = Counter()
        for g, val in y[d].items():
            assert val % (p**d) == 0
            fibers[tuple(x % p for x in g)] += val
        assert fibers == Counter({g: p**3*n for g, n in h[d].items()})
        D2, V2 = 0, 0
        for g in product(range(N), repeat=3):
            H = h[d][tuple(x % p for x in g)]
            diff = y[d][g]-H
            if H <= p**d:
                D2 += diff**2
            else:
                V2 += diff**2
        if d == 0:
            assert D2 == V2 == 0
        print("Repeated prime, deficiency, parent tuples, D2, V2",
              p, d, h[d].total(), D2, V2)
    for color in range(3):
        points = sum(children[7*color:7*color+7], [])
        assert len(set(points)) == N
        base = Counter(add3(*t, p) for t in product(lines[color], repeat=3))
        new = Counter(add3(*t, N) for t in product(points, repeat=3))
        inc = sum(v*v for v in new.values())-p**3*sum(v*v for v in base.values())
        assert inc*p**6 >= N**3*(p**2-1)**3
        assert max(new.values()) >= max(max(base.values()), p**2)
        print("Color, projection increment numerator, peak",
              color+1, inc, max(new.values()))


if __name__ == "__main__":
    seed = seed_repeats()
    third_moments((0, 0, 1, 1), 1)
    third_moments((0, 0, 0), 2)
    second_lift(seed)
    print("All finite checks passed.")
