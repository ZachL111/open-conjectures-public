"""Checks for the manuscript on Conjectures 7.7, 7.9 and 7.10 of Guo and Wang (arXiv:1705.06236).

Run with:  python3 -I verify.py > actual.txt ; diff -u verify.txt actual.txt
Python 3.9 or later, standard library only, exact integer arithmetic throughout.

Part R checks the finite residue statements used in the proofs (Lemma 7, the residue tables of
Section 6, the root analysis in Sections 3 and 7) for every order d up to a bound.
Part P checks the three conjectures themselves as polynomial divisibilities, for every j >= 0 at
once, by the reduction described in the Verification section of the paper.
Part N runs negative controls: perturbed statements that must fail.
None of this is needed for the proofs; it guards against slips in them.
"""
import itertools
import sys

if not __debug__:
    raise RuntimeError("Run these checks with Python assertions enabled")

if sys.version_info < (3, 9):
    raise SystemExit("Python 3.9 or later is required")


# ---------------------------------------------------------------- polynomials in Z[q]

def trim(p):
    p = list(p)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def add(p, q):
    r = [0] * max(len(p), len(q))
    for i, c in enumerate(p):
        r[i] += c
    for i, c in enumerate(q):
        r[i] += c
    return trim(r)


def scale(p, c):
    return trim([c * x for x in p])


def shift(p, s):
    return [0] * s + list(p)


def _pack(p, nb):
    pos = bytearray(nb * len(p))
    neg = bytearray(nb * len(p))
    for i, c in enumerate(p):
        if c > 0:
            pos[i * nb:(i + 1) * nb] = c.to_bytes(nb, 'little')
        elif c < 0:
            neg[i * nb:(i + 1) * nb] = (-c).to_bytes(nb, 'little')
    return int.from_bytes(pos, 'little') - int.from_bytes(neg, 'little')


def mul(p, q):
    """Exact product by Kronecker substitution with balanced digits."""
    mp = max(abs(c) for c in p)
    mq = max(abs(c) for c in q)
    if mp == 0 or mq == 0:
        return [0]
    B = mp.bit_length() + mq.bit_length() + min(len(p), len(q)).bit_length() + 2
    nb = (B + 7) // 8
    n = len(p) + len(q) - 1
    X = _pack(p, nb) * _pack(q, nb) + int.from_bytes((b'\x00' * (nb - 1) + b'\x80') * n, 'little')
    assert X >= 0
    bs = X.to_bytes(nb * n + 1, 'little')
    assert bs[nb * n] == 0
    half = 1 << (8 * nb - 1)
    return trim([int.from_bytes(bs[i * nb:(i + 1) * nb], 'little') - half for i in range(n)])


def power(p, e):
    r, b = [1], p
    while e:
        if e & 1:
            r = mul(r, b)
        e >>= 1
        if e:
            b = mul(b, b)
    return r


def divmod_monic(p, d):
    p, d = trim(p), trim(d)
    lc, dd = d[-1], len(d) - 1
    assert lc in (1, -1)
    if len(p) - 1 < dd:
        return [0], p
    qt = [0] * (len(p) - dd)
    for i in range(len(p) - 1, dd - 1, -1):
        c = p[i] * lc
        if c:
            qt[i - dd] = c
            base = i - dd
            for t in range(dd + 1):
                p[base + t] -= c * d[t]
    return trim(qt), trim(p[:dd] if dd > 0 else [0])


def exact_div(p, d):
    qt, r = divmod_monic(p, d)
    assert not any(r)
    return qt


def red(p, M):
    return divmod_monic(p, M)[1]


def mulmod(a, b, M):
    return red(mul(a, b), M)


def powmod(b, e, M):
    r, b = [1], red(b, M)
    while e:
        if e & 1:
            r = mulmod(r, b, M)
        e >>= 1
        if e:
            b = mulmod(b, b, M)
    return r


def qint(n):
    return [1] * n if n > 0 else [0]


_G = {}


def gauss(n, k):
    """q-binomial coefficient by the product formula, exact division by 1-q^i."""
    if k < 0 or k > n:
        return [0]
    k = min(k, n - k)
    if (n, k) not in _G:
        p = [1]
        for i in range(1, k + 1):
            a = n - i + 1
            p = add(p, shift(scale(p, -1), a))          # times (1 - q^a)
            r = [0] * (len(p) - i)                         # divide by (1 - q^i)
            for t in range(len(r)):
                r[t] = p[t] + (r[t - i] if t >= i else 0)
            assert all(p[t] + (r[t - i] if 0 <= t - i < len(r) else 0) == 0 for t in range(len(r), len(p)))
            p = trim(r)
        _G[(n, k)] = p
    return _G[(n, k)]


def ballot(w, k):
    """A_{w,k}(q) = G(2w, w-k) - G(2w, w-k-1), the difference form (1.8) of the source."""
    return add(gauss(2 * w, w - k), scale(gauss(2 * w, w - k - 1), -1))


_C = {}


def cyc(d):
    if d not in _C:
        p = [-1] + [0] * (d - 1) + [1]
        for e in range(1, d):
            if d % e == 0:
                p = exact_div(p, cyc(e))
        _C[d] = p
    return _C[d]


def phi_order(p, d):
    e = 0
    while True:
        qt, r = divmod_monic(p, cyc(d))
        if any(r):
            return e
        e, p = e + 1, qt


# ---------------------------------------------------------------- orders at Phi_d (d >= 2)

def ord_int(N, d):
    return 1 if N % d == 0 else 0


def ord_gauss(N, K, d):
    return N // d - K // d - (N - K) // d


def ord_ballot(w, k, d):
    return ord_int(2 * k + 1, d) + ord_gauss(2 * w + 1, w - k, d) - ord_int(2 * w + 1, d)


def lemma7(res, cut, d):
    """Hypothesis of Lemma 7: (i) a low and a high residue with sum < d-1, or
    (ii) all residues high and the least one at most the residue of the cutoff."""
    low = [c for c in res if 2 * c < d]
    high = [c for c in res if 2 * c >= d]
    if low and high and min(low) + min(high) < d - 1:
        return 1
    if not low and min(res) <= cut:
        return 2
    return 0


ROWS = {
    # row: (node multipliers, prefactor arguments as (a, b) meaning [a n + b], modulus)
    1: ((3, 2, 1), [(4, 1)], ('G/I', 6, 1, 1)),
    2: ((3, 2, 1), [(4, 1)], ('G/I', 6, 1, 3)),
    3: ((4, 2, 1), [(8, 1)], ('G', 8, 1, 3)),
    4: ((4, 3, 2), [(6, 1), (8, 1)], ('G', 8, 1, 3)),
}


def row_orders(row, c, d):
    """(order of the modulus, order of the prefactor) at Phi_d when n = c mod d.
    For K <= N the Gaussian order is 1 exactly when K mod d > N mod d."""
    ids, pre, (kind, a, b, t) = ROWS[row]
    N, K = (a * c + b) % d, (t * c) % d
    o = 1 if K > N else 0
    if kind == 'G/I':
        o -= 1 if N == 0 else 0
    lo = sum(1 for (x, y) in pre if (x * c + y) % d == 0)
    return o, lo


def table_pair(row, c, d):
    """The pair (i, j) chosen in the tables of Section 6, or None for the all-high branch."""
    if row <= 2:
        h = 6 * c // d
        if h == 1:
            return (1, 3) if 4 * c < d else (1, 2)
        if h == 2:
            return (3, 2)
        if h == 3:
            return (2, 1)
        if h == 4:
            return (3, 1) if 4 * c < 3 * d else (3, 2)
        assert h == 5
        return None
    h = 8 * c // d
    if h == 1:
        if row == 3:
            return (1, 4)
        return (2, 4) if 6 * c < d else (2, 3)
    if h == 2:
        return (4, 2)
    if h == 3:
        return (1, 4) if row == 3 else (3, 4)
    if h == 4:
        return (2, 1) if row == 3 else (2, 3)
    if h == 5:
        return (2, 4)
    if h == 6:
        return (4, 2) if row == 3 else (3, 2)
    assert h == 7
    return None


def part_r():
    print("Part R: residue statements")
    # R1, R2: Theorem 2 rows (Section 6); every order d up to DMAX and every residue of n.
    DMAX = 700
    for row in (1, 2, 3, 4):
        ids = ROWS[row][0]
        roots = 0
        cases = {1: 0, 2: 0}
        for d in range(2, DMAX + 1):
            for c in range(d):
                o, lo = row_orders(row, c, d)
                assert 0 <= o <= 1            # the modulus is squarefree
                if o == 0 or lo > 0:
                    continue
                roots += 1
                res = [(i * c) % d for i in ids]
                kind = lemma7(res, c, d)
                assert kind, (row, d, c)
                cases[kind] += 1
                pr = table_pair(row, c, d)
                if pr is None:
                    assert kind == 2 and all(d <= 2 * ((i * c) % d) <= 2 * c for i in ids)
                else:
                    u, v = (pr[0] * c) % d, (pr[1] * c) % d
                    assert pr[0] in ids and pr[1] in ids
                    assert 2 * u < d <= 2 * v and u + v < d - 1, (row, d, c, pr)
        print("  R1/R2 row %d: d <= %d, %d root residues, Lemma 7 (i) %d, (ii) %d, table branch confirmed for all"
              % (row, DMAX, roots, cases[1], cases[2]))
    # R3: consecutive lists.
    DMAX = 300
    roots = tests = 0
    kinds = {1: 0, 2: 0}
    for d in range(2, DMAX + 1):
        for c in range(d):
            o = (1 if c > (2 * c) % d else 0) - (1 if (c + 1) % d == 0 else 0)
            assert 0 <= o <= 1
            if o == 0:
                continue
            assert 2 * c >= d and c <= d - 2
            roots += 1
            for m in range(1, d + 2):
                tests += 1
                kind = lemma7([(c + i) % d for i in range(m)], c, d)
                assert kind
                kinds[kind] += 1
    print("  R3 consecutive: d <= %d, %d root residues, %d lists (m <= d+1), all satisfy Lemma 7, case (i) %d, case (ii) %d" % (DMAX, roots, tests, kinds[1], kinds[2]))
    # R4: double roots of the moment moduli.
    DMAX = 300
    doubles = 0
    for d in range(2, DMAX + 1):
        for al in range(d):
            for be in range(d):
                oD = (1 if (al + be + 1) % d == 0 else 0) + (1 if al > (al + be) % d else 0)
                assert oD <= 1
                for eps in (0, 1):
                    for r in (0, 1, 2):
                        o = oD + (1 if r >= 1 and al == 0 else 0) + (1 if r >= 2 - eps and be == 0 else 0)
                        assert o <= 2
                        if o < 2:
                            continue
                        doubles += 1
                        assert r >= 1 and (al, be) in ((0, 0), (0, d - 1), (d - 1, 0))
                        for ka in range(d):
                            last = 1 if (be - ka) % d > (al + be + 1) % d else 0
                            assert last or ka in (0, d - 1)
    print("  R4 moments: d <= %d, %d double-root residue cases, each summand vanishes there" % (DMAX, doubles))
    # R5: the local reflection of Lemma 7, checked exactly modulo Phi_d.
    pairs = signs = 0
    for d in range(2, 15):
        M = cyc(d)
        for w in range(1, 3 * d + 1):
            c = w % d
            for k in range(w + 1):
                assert phi_order(ballot(w, k), d) == ord_ballot(w, k, d)
            for l in range(0, w // d + 1):
                for s in range(0, d):
                    if 2 * s + 1 >= d:
                        continue
                    k, kp = l * d + s, l * d + d - 1 - s
                    if kp > w:
                        continue
                    pairs += 1
                    ok = (ord_ballot(w, k, d) == 0)
                    assert ok == (ord_ballot(w, kp, d) == 0)
                    assert ok == ((c >= s) if 2 * c < d else (c >= d - 1 - s))
                    if ok and 2 * c >= d:
                        signs += 1
                        assert any(red(ballot(w, k), M))      # negative control: A_{w,k} alone is a unit at zeta
                        assert not any(red(add(ballot(w, k), ballot(w, kp)), M))
                        e1 = add(shift([(-1) ** k], k * (k + 1) // 2), shift([-(-1) ** kp], kp * (kp + 1) // 2))
                        assert not any(red(e1, M))
    print("  R5 Lemma 7 core: orders of A_{w,k} at Phi_d match the floor formula (d <= 14, w <= 3d);"
          " %d reflected pairs, %d all-high pairs with A_{w,k'} = -A_{w,k} and equal sign phases mod Phi_d"
          % (pairs, signs))


# ---------------------------------------------------------------- Part P: all j at once

def build(f):
    if f[0] == 'I':
        return qint(f[1])
    if f[0] == 'G':
        return gauss(f[1], f[2])
    return ballot(f[1], f[2])


def ordf(f, d):
    if f[0] == 'I':
        return ord_int(f[1], d)
    if f[0] == 'G':
        return ord_gauss(f[1], f[2], d)
    return ord_ballot(f[1], f[2], d)


def zero_factor(f):
    return (f[0] == 'I' and f[1] <= 0) or (f[0] == 'G' and not 0 <= f[2] <= f[1])


PCHECKS = [0]


def check_all_j(terms, modf, dmax):
    """terms: (sign, a, b, [(factor, exponent)]) for sign q^{j a + b} prod factor^exponent.
    True iff the modulus divides sum_k term_k in Z[q, 1/q] for every j >= 0."""
    terms = [t for t in terms if not any(zero_factor(f) for f, x in t[3] if x > 0)]
    if not terms:
        return True
    bmin = min(t[2] for t in terms)
    for d in range(2, dmax + 1):
        e = sum(x * ordf(f, d) for f, x in modf)
        if e <= 0:
            continue
        live = [t for t in terms if sum(x * ordf(f, d) for f, x in t[3]) < e]
        if not live:
            continue
        M = power(cyc(d), e)
        red_terms = []
        for sg, a, b, fs in live:
            p = [1]
            for f, x in fs:
                p = mulmod(p, powmod(build(f), x, M), M)
            red_terms.append((sg, a, b - bmin, p))
        for j in range(d * e):
            PCHECKS[0] += 1
            tot = [0]
            for sg, a, b, p in red_terms:
                tot = add(tot, scale(mulmod(p, powmod([0, 1], j * a + b, M), M), sg))
            if any(red(tot, M)):
                return False
    return True


def eta(k, alt):
    return ((-1) ** k, k * k + k, k * (k + 1) // 2) if alt else (1, k * k + k, 0)


def c77(n, rst, alt, row):
    ids, pre, (kind, a, b, t) = ROWS[row]
    terms = []
    for k in range(n + 1):
        sg, aa, bb = eta(k, alt)
        fs = [(('I', x * n + y), 1) for x, y in pre] + [(('A', i * n, k), e) for i, e in zip(ids, rst)]
        terms.append((sg, aa, bb, fs))
    modf = [(('G', a * n + b, t * n), 1)] + ([(('I', a * n + b), -1)] if kind == 'G/I' else [])
    return terms, modf, 8 * n + 1


def c79(n, rs, alt):
    terms = []
    for k in range(n + 1):
        sg, a, b = eta(k, alt)
        terms.append((sg, a, b, [(('A', n + i, k), x) for i, x in enumerate(rs)]))
    return terms, [(('G', 2 * n, n), 1), (('I', n + 1), -1)], 2 * n


def moments(ns, r, alt, which):
    """which = 1: Theorem 1.1 of the source, (1.4) or (1.5); which = 2: Theorem 1.2."""
    m, nn = len(ns), list(ns) + [ns[0]]
    a, b = ns[0], ns[-1]
    terms = []
    for k in range(a + 1):
        if which == 1:
            sg, e = ((-1) ** k, k * (k - 1) // 2 - 2 * r * k) if alt else (1, -(2 * r + 1) * k)
            fs = [(('I', 2 * k + 1), 2 * r + 1)]
        else:
            sg, e = ((-1) ** k, k * (k - 1) // 2 - r * k) if alt else (1, -(r + 1) * k)
            fs = [(('I', 2 * k + 1), 1)] + ([(('I', k), r), (('I', k + 1), r)] if r else [])
        fs += [(('G', nn[i] + nn[i + 1] + 1, nn[i] - k), 1) for i in range(m)]
        terms.append((sg, k * k + k, e, fs))
    modf = [(('I', a + b + 1), 1), (('G', a + b, a), 1)]
    if which == 2:
        if r >= 1:
            modf.append((('I', a), 1))
        if (r >= 2) if not alt else (r >= 1):
            modf.append((('I', b), 1))
    return terms, modf, 2 * max(ns) + 1


def part_p():
    print("Part P: the conjectures as divisibilities, every j >= 0")
    cnt = 0
    for n in range(1, 13):
        for rst in itertools.product((1, 2, 3), repeat=3):
            if sum(rst) % 2:
                for alt in (0, 1):
                    for row in (1, 2, 3, 4):
                        assert check_all_j(*c77(n, rst, alt, row)), (n, rst, alt, row)
                        cnt += 1
    print("  Conjecture 7.7: n <= 12, r,s,t in {1,2,3} with odd sum, both weights, four parts: %d cases hold" % cnt)
    cnt = 0
    for n in range(1, 13):
        for m in range(1, 5):
            for rs in itertools.product((1, 2, 3) if m <= 2 else (1, 2), repeat=m):
                if sum(rs) % 2:
                    for alt in (0, 1):
                        assert check_all_j(*c79(n, rs, alt)), (n, rs, alt)
                        cnt += 1
    assert cnt == 432
    print("  Conjecture 7.9: n <= 12, m <= 4, r_i = 1..3 (m <= 2) or 1..2 (m = 3, 4), odd total power: %d cases hold" % cnt)
    cnt = 0
    for m in range(1, 4):
        for ns in itertools.product(range(1, 7 if m < 3 else 5), repeat=m):
            for r in range(0, 5):
                for alt in (0, 1):
                    for which in (1, 2):
                        assert check_all_j(*moments(ns, r, alt, which)), (ns, r, alt, which)
                        cnt += 1
    print("  Conjecture 7.10: m <= 3, n_i <= 6 (m < 3) or <= 4 (m = 3), r <= 4, both theorems, both forms:"
          " %d cases hold" % cnt)
    print("  residue classes tested in Part P: %d" % PCHECKS[0])


def part_n():
    print("Part N: negative controls (each must fail somewhere)")
    f = sum(1 for n in (5, 8, 12) for row in (1, 2, 3, 4) for alt in (0, 1)
            if not check_all_j(*c77(n, (1, 1, 2), alt, row)))
    print("  7.7 with even total power (1,1,2), n in {5,8,12}: %d of 24 fail" % f)
    f = sum(1 for n in range(1, 11) for alt in (0, 1) if not check_all_j(*c79(n, (1, 1), alt)))
    print("  7.9 with even total power (1,1), n <= 10: %d of 20 fail" % f)
    f = 0
    for ns in ((3,), (4,), (5,), (3, 4), (5, 2), (4, 4), (2, 3, 4)):
        for alt in (0, 1):
            T, M, D = moments(ns, 1, alt, 1)
            T = [(sg, a, b, [(g, 2 if g == ('I', 2 * k + 1) and x == 3 else x) for g, x in fs])
                 for k, (sg, a, b, fs) in enumerate(T)]
            f += not check_all_j(T, M, D)
    print("  Theorem 1.1 with [2k+1]^2 in place of [2k+1]^3: %d of 14 fail" % f)
    f = 0
    for ns in ((3,), (4,), (5,), (3, 4), (5, 2), (4, 5), (2, 3, 4)):
        T, M, D = moments(ns, 1, 0, 2)
        f += not check_all_j(T, M + [(('I', ns[-1]), 1)], D)
    print("  Theorem 1.2 (first form, r = 1) with an extra factor [n_m]: %d of 7 fail" % f)


if __name__ == '__main__':
    part_r()
    part_p()
    part_n()
    print("All checks passed")
