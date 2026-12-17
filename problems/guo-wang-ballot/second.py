"""Second, independent check of Conjectures 7.7, 7.9 and 7.10 of Guo and Wang (arXiv:1705.06236).

Run with:  python3 -I second.py > actual2.txt ; diff -u second.txt actual2.txt
Standard library only.  This program shares no code with verify.py and uses different methods:
q-binomials from the q-Pascal rule, ballot numbers from the ratio form q^{w-k}[2k+1]/[2w+1] G(2w+1,w-k),
schoolbook multiplication, and one full long division by the whole modulus for each fixed phase.
Phases tested: q^{f(k(k+1))} for several integer polynomials f, including j k(k+1) with j > m.
"""
import itertools

if not __debug__:
    raise RuntimeError("Run these checks with Python assertions enabled")

def norm(p):
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def padd(p, q):
    out = [0] * max(len(p), len(q))
    for i in range(len(p)):
        out[i] += p[i]
    for i in range(len(q)):
        out[i] += q[i]
    return norm(out)


def pmul(p, q):
    out = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if a:
            for t, b in enumerate(q):
                out[i + t] += a * b
    return norm(out)


def ppow(p, e):
    out = [1]
    for _ in range(e):
        out = pmul(out, p)
    return out


def pdiv(p, d):
    """Long division by d with leading coefficient 1; returns (quotient, remainder)."""
    p = list(p)
    assert d[-1] == 1
    n = len(d) - 1
    if len(p) <= n:
        return [0], p
    qt = [0] * (len(p) - n)
    for i in range(len(p) - 1, n - 1, -1):
        c = p[i]
        if c:
            qt[i - n] = c
            for t in range(n + 1):
                p[i - n + t] -= c * d[t]
    return norm(qt), norm(p[:n] or [0])


def exact(p, d):
    qt, r = pdiv(p, d)
    assert not any(r), "inexact"
    return qt


def mono(e, c=1):
    return [0] * e + [c]


def bracket(n):
    return [1] * n if n > 0 else [0]


ROWS_PASCAL = {}


def gbin(n, k):
    """q-Pascal: G(n,k) = G(n-1,k-1) + q^k G(n-1,k)."""
    if k < 0 or k > n:
        return [0]
    if k == 0 or k == n:
        return [1]
    key = (n, k)
    if key not in ROWS_PASCAL:
        ROWS_PASCAL[key] = padd(gbin(n - 1, k - 1), pmul(mono(k), gbin(n - 1, k)))
    return ROWS_PASCAL[key]


BAL = {}


def ballot(w, k):
    """A_{w,k} = q^{w-k} [2k+1] G(2w+1, w-k) / [2w+1]."""
    if (w, k) not in BAL:
        BAL[(w, k)] = exact(pmul(mono(w - k), pmul(bracket(2 * k + 1), gbin(2 * w + 1, w - k))), bracket(2 * w + 1))
    return BAL[(w, k)]


def laurent_sum(terms):
    """terms: (exponent, polynomial).  Returns q^{-min exponent} times the sum, a polynomial."""
    e0 = min(e for e, p in terms)
    out = [0]
    for e, p in terms:
        out = padd(out, [0] * (e - e0) + p)
    return out


def divides(mod, p):
    return not any(pdiv(p, mod)[1])


PHASES = [('j=0', lambda x: 0), ('j=1', lambda x: x), ('j=2', lambda x: 2 * x), ('j=5', lambda x: 5 * x),
          ('f=-3x', lambda x: -3 * x), ('f=x^2-2x', lambda x: x * x - 2 * x)]


def weight(k, f, alt):
    """eta_k = q^{f(k(k+1))} or (-1)^k q^{binom(k+1,2) + f(k(k+1))}: (sign, exponent)."""
    e = f(k * (k + 1))
    return ((-1) ** k, e + k * (k + 1) // 2) if alt else (1, e)


def conj77():
    count = 0
    for n in range(1, 9):
        D1 = exact(gbin(6 * n + 1, n), bracket(6 * n + 1))
        D2 = exact(gbin(6 * n + 1, 3 * n), bracket(6 * n + 1))
        D3 = gbin(8 * n + 1, 3 * n)
        rows = [((3, 2, 1), bracket(4 * n + 1), D1), ((3, 2, 1), bracket(4 * n + 1), D2),
                ((4, 2, 1), bracket(8 * n + 1), D3), ((4, 3, 2), pmul(bracket(6 * n + 1), bracket(8 * n + 1)), D3)]
        for rst in ((1, 1, 1), (2, 1, 2), (1, 3, 1)):
            for ids, L, D in rows:
                prods = [pmul(pmul(ppow(ballot(ids[0] * n, k), rst[0]), ppow(ballot(ids[1] * n, k), rst[1])),
                              ppow(ballot(ids[2] * n, k), rst[2])) for k in range(n + 1)]
                for name, f in PHASES[:4] + PHASES[4:] if n <= 6 else PHASES[:4]:
                    for alt in (0, 1):
                        terms = []
                        for k in range(n + 1):
                            sg, e = weight(k, f, alt)
                            terms.append((e, [sg * c for c in prods[k]]))
                        assert divides(D, pmul(L, laurent_sum(terms))), (n, rst, ids, name, alt)
                        count += 1
    print("Conjecture 7.7: n <= 8, (r,s,t) in {(1,1,1),(2,1,2),(1,3,1)}, four parts, both weights, "
          "phases j = 0,1,2,5 (and f = -3x, x^2-2x for n <= 6): %d divisibilities hold" % count)


def conj79():
    count = 0
    for n in range(1, 10):
        C = exact(gbin(2 * n, n), bracket(n + 1))
        for rs in ((1,), (3,), (1, 2), (2, 1), (1, 1, 1), (2, 2, 1), (1, 1, 1, 2), (1, 2, 1, 1)):
            prods = []
            for k in range(n + 1):
                p = [1]
                for i, r in enumerate(rs):
                    p = pmul(p, ppow(ballot(n + i, k), r))
                prods.append(p)
            for name, f in PHASES:
                for alt in (0, 1):
                    terms = [(weight(k, f, alt)[1], [weight(k, f, alt)[0] * c for c in prods[k]]) for k in range(n + 1)]
                    assert divides(C, laurent_sum(terms)), (n, rs, name, alt)
                    count += 1
    print("Conjecture 7.9: n <= 9, eight exponent lists with m <= 4, six phases, both weights: "
          "%d divisibilities hold" % count)


def conj710():
    count = 0
    for m in (1, 2, 3):
        for ns in itertools.product(range(1, 5 if m < 3 else 4), repeat=m):
            nn = list(ns) + [ns[0]]
            a, b = ns[0], ns[-1]
            D = pmul(bracket(a + b + 1), gbin(a + b, a))
            W = []
            for k in range(a + 1):
                p = [1]
                for i in range(m):
                    p = pmul(p, gbin(nn[i] + nn[i + 1] + 1, nn[i] - k))
                W.append(p)
            for r in range(0, 4):
                for j in range(m + 1, m + 4):     # only j > m is new
                    assert j > m
                    for alt in (0, 1):
                        # Theorem 1.1, (1.4) and (1.5)
                        terms = []
                        for k in range(a + 1):
                            if alt:
                                sg, e = (-1) ** k, k * (k - 1) // 2 + j * (k * k + k) - 2 * r * k
                            else:
                                sg, e = 1, j * (k * k + k) - (2 * r + 1) * k
                            terms.append((e, [sg * c for c in pmul(ppow(bracket(2 * k + 1), 2 * r + 1), W[k])]))
                        assert divides(D, laurent_sum(terms)), ('1.1', ns, r, j, alt)
                        # Theorem 1.2
                        terms = []
                        for k in range(a + 1):
                            if alt:
                                sg, e = (-1) ** k, k * (k - 1) // 2 + j * (k * k + k) - r * k
                            else:
                                sg, e = 1, j * (k * k + k) - (r + 1) * k
                            body = pmul(pmul(bracket(2 * k + 1), ppow(pmul(bracket(k), bracket(k + 1)), r)), W[k])
                            terms.append((e, [sg * c for c in body]))
                        M = D
                        if min(1, r):
                            M = pmul(M, bracket(a))
                        if (min(1, r * (r - 1) // 2) if not alt else min(1, r)):
                            M = pmul(M, bracket(b))
                        assert divides(M, laurent_sum(terms)), ('1.2', ns, r, j, alt)
                        count += 2
    print("Conjecture 7.10: m <= 3, n_i <= 4 (m < 3) or <= 3 (m = 3), r <= 3, j = m+1..m+3, both forms of "
          "Theorems 1.1 and 1.2: %d divisibilities hold" % count)


def controls():
    bad = 0
    for n in (5, 6):
        D1 = exact(gbin(6 * n + 1, n), bracket(6 * n + 1))
        prods = [pmul(pmul(ballot(3 * n, k), ballot(2 * n, k)), ppow(ballot(n, k), 2)) for k in range(n + 1)]
        terms = [(0, p) for p in prods]
        bad += not divides(D1, pmul(bracket(4 * n + 1), laurent_sum(terms)))
    for n in range(2, 8):
        C = exact(gbin(2 * n, n), bracket(n + 1))
        terms = [(0, pmul(ballot(n, k), ballot(n + 1, k))) for k in range(n + 1)]
        bad += not divides(C, laurent_sum(terms))
    print("Controls with even total power (7.7 part 1 at n = 5, 6; 7.9 with (1,1) at n = 2..7): %d of 8 fail" % bad)


if __name__ == '__main__':
    conj77()
    conj79()
    conj710()
    controls()
    print("Second check passed")
