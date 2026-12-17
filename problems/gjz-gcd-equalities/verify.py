"""Checks for the manuscript on Conjecture 5.4 of Guo, Jouhet and Zeng.

Standard library only, exact integer arithmetic only. Python 3.9 or later.
Run:  python3 -I verify.py > actual.log && diff -u expected.log actual.log

Sections [1] to [7] are the finite computations that the proofs in main.tex use.
Section [8] repeats some theorems numerically for small n; it is a sanity check only.
"""
import sys
from math import comb, factorial

if not __debug__:
    raise RuntimeError("Run these checks with Python assertions enabled")

if sys.version_info < (3, 9):
    raise SystemExit("Python 3.9 or later is needed")

FAILURES = []


def check(cond, what):
    if not cond:
        FAILURES.append(what)
        print("FAIL:", what)


# ---------------------------------------------------------------- definitions
def S(s, n):
    """S_s(n) = sum_{k=-n}^{n} (-1)^k C(2n, n+k)^s."""
    return sum((-1) ** (k % 2) * comb(2 * n, n + k) ** s for k in range(-n, n + 1))


def H(s, n):
    q, r = divmod(S(s, n), comb(2 * n, n))
    assert r == 0
    return q


def digits_msb(n, base):
    out = []
    while n:
        out.append(n % base)
        n //= base
    return out[::-1]


def beta(n):
    """Ones in base 7 not immediately followed by 4, 5 or 6 (digits read from the left)."""
    d = digits_msb(n, 7)
    return sum(1 for i, x in enumerate(d) if x == 1 and not (i + 1 < len(d) and d[i + 1] in (4, 5, 6)))


def gamma(n):
    """Ones in base 13 followed by one of 7..12, possibly after a run of sixes."""
    d = digits_msb(n, 13)
    c = 0
    for i, x in enumerate(d):
        if x == 1:
            j = i + 1
            while j < len(d) and d[j] == 6:
                j += 1
            if j < len(d) and 7 <= d[j] <= 12:
                c += 1
    return c


def alpha(n):
    """Maximal blocks of nonzero ternary digits that contain a 2."""
    c, cur = 0, False
    for x in digits_msb(n, 3) + [0]:
        if x == 0:
            c += cur
            cur = False
        elif x == 2:
            cur = True
    return c


def digit_carry(n, p):
    """Pairs (x_i, b_i): base-p digits of n from the units digit up, with the carry b_i
    entering position i when n is doubled. One extra pair is added if 2n is longer."""
    out, b = [], 0
    while n or b:
        x = n % p
        out.append((x, b))
        b = (2 * x + b) // p
        n //= p
    return out


def delta(n, p):
    """Distinguished positions: (digit 1, carry 0) at p = 7, (digit 1, carry 1) at p = 13."""
    target = {7: (1, 0), 13: (1, 1)}[p]
    return sum(1 for xb in digit_carry(n, p) if xb == target)


def nu(a, p):
    if a == 0:
        return float("inf")
    v = 0
    while a % p == 0:
        a //= p
        v += 1
    return v


# ---------------------------------------------------------------- local factors
def local_terms(x, b):
    """Weights and binomials of the numerator T_s(x,b):
    b = 0: sum_{k=-x}^{x} (-1)^k C(2x, x-k)^s;  b = 1: sum_{k=0}^{x} (-1)^k (2k+1) C(2x+1, x-k)^s."""
    v = 2 * x + b
    if b == 0:
        return [((-1) ** (k % 2), comb(v, x - k)) for k in range(-x, x + 1)]
    return [((-1) ** k * (2 * k + 1), comb(v, x - k)) for k in range(x + 1)]


def local_den(x, b):
    """D(x,b) = (2x+b)! / x!^2, so that ell_s(x,b) = T_s(x,b) / D(x,b)."""
    return factorial(2 * x + b) // factorial(x) ** 2


def ell_exact(s, x, b):
    q, r = divmod(sum(w * c ** s for w, c in local_terms(x, b)), local_den(x, b))
    assert r == 0
    return q


def ell_mod(p, s, x, b):
    """ell_s(x,b) mod p, from T_s mod p^(e+1) with e = nu_p(D) in {0,1}."""
    D = local_den(x, b)
    e = 0
    while D % p == 0:
        D //= p
        e += 1
    assert e <= 1
    m = p ** (e + 1)
    T = sum(w * pow(c, s, m) for w, c in local_terms(x, b)) % m
    assert T % p ** e == 0
    return (T // p ** e) * pow(D, -1, p) % p


def Z(t, X, Y):
    """Chain sum Z_t(X,Y): v_0 = 1, v_{i+1}(z) = sum_u C(z,u) C(Y, X-u) v_i(u); value v_t(X)."""
    v = [1] * (X + 1)
    for _ in range(t):
        v = [sum(comb(z, u) * comb(Y, X - u) * v[u] for u in range(z + 1)) for z in range(X + 1)]
    return v[X]


print("Guo, Jouhet and Zeng, Conjecture 5.4: verification transcript")
print()

# ---------------------------------------------------------------- [1]
print("[1] Digit statistics against the examples printed on page 12 of the source")
for name, f, n, want in [("alpha", alpha, 185, 2), ("alpha", alpha, 1640, 4), ("beta", beta, 2480, 1),
                         ("beta", beta, 400, 4), ("gamma", gamma, 3296, 1), ("gamma", gamma, 97110800, 4)]:
    got = f(n)
    print("  %s(%d) = %d" % (name, n, got))
    check(got == want, "%s(%d)" % (name, n))
check(min(n for n in range(1, 2000) if alpha(n) == 4) == 1640, "first alpha = 4")
check(min(n for n in range(1, 2000) if beta(n) == 4) == 400, "first beta = 4")
print("  first n with alpha(n) = 4 is 1640, first n with beta(n) = 4 is 400: confirmed")
# gamma equals the number of base-13 digits 1 with incoming carry 1; beta* <= beta
N1 = 200000
for n in range(1, N1):
    if gamma(n) != delta(n, 13):
        check(False, "gamma = carry count at %d" % n)
        break
    if delta(n, 7) > beta(n):
        check(False, "beta* <= beta at %d" % n)
        break
print("  gamma(n) = number of 13-ary ones with incoming carry 1, and beta*(n) <= beta(n), for all %d values n < %d" % (N1 - 1, N1))
print()

# ---------------------------------------------------------------- [2]
print("[2] The refutation at n = 74")
C74 = comb(148, 74)
S74 = S(4, 74)
H74, rem = divmod(S74, C74)
check(rem == 0, "C(148,74) divides S_4(74)")
print("  C(148,74) =", C74)
print("  H_4(74) = S_4(74)/C(148,74) =", H74)
print("  H_4(74) mod 7 =", H74 % 7, "; beta(74) =", beta(74), "; gamma(74) =", gamma(74))
check(H74 % 7 == 5 and beta(74) == 1 and gamma(74) == 0, "n = 74 data")
check(S74 % (7 * C74) == 5 * C74, "S_4(74) mod 7 C(148,74)")
print("  S_4(74) mod 7*C(148,74) = 5*C(148,74), so the predicted 7*C(148,74) does not divide S_4(74)")
print("  local factors: ell_4(4,0) = H_4(4) = %d, ell_4(3,1) = %d, ell_4(1,1) = %d"
      % (ell_exact(4, 4, 0), ell_exact(4, 3, 1), ell_exact(4, 1, 1)))
check(digit_carry(74, 7) == [(4, 0), (3, 1), (1, 1)], "74 in base 7 with carries")
check(ell_exact(4, 4, 0) * ell_exact(4, 3, 1) * ell_exact(4, 1, 1) % 7 == 5, "product of local factors")
for n in (75, 76):
    h = H(4, n)
    print("  n = %d: beta = %d, H_4(n) mod 7 = %d" % (n, beta(n), h % 7))
    check(beta(n) == 1 and h % 7 != 0, "n = %d" % n)
from math import gcd
fail1, fail0, R1, R0, diff = [], [], 0, 0, []
for n in range(1, 400):
    row = [comb(2 * n, j) for j in range(2 * n + 1)]

    def Hs(s):
        q, r = divmod(sum((-1) ** ((j - n) % 2) * c ** s for j, c in enumerate(row)), row[n])
        assert r == 0
        return q

    if beta(n) != delta(n, 7):
        diff.append(n)
    for pred, j, fails in ((7 ** beta(n) * 13 ** gamma(n), 1, fail1), (3 ** alpha(n), 0, fail0)):
        g = 0
        for R in range(1, 8):
            g = gcd(g, Hs(3 * R + j))
            if g == pred:
                break
        if g != pred:
            fails.append(n)
            if j == 1:
                check(g == 7 ** delta(n, 7) * 13 ** gamma(n), "corrected gcd at n = %d" % n)
                print("  n = %d: gcd(H_4, ..., H_22) = %d" % (n, g))
        elif j == 1:
            R1 = max(R1, R)
        else:
            R0 = max(R0, R)
print("  n < 400: beta(n) != beta*(n) exactly for n in", diff)
print("  n < 400: gcd(H_4,...,H_{3R+1}) = 7^beta 13^gamma for some R <= %d except at n in %s" % (R1, fail1))
print("  at these n the gcd of H_4, ..., H_22 is 7^beta* 13^gamma, so this holds for every n < 400")
print("  n < 400: gcd(H_3,...,H_{3R}) = 3^alpha for some R <= %d at every n" % R0)
check(diff == [74, 75, 76] and fail1 == [74, 75, 76] and fail0 == [], "n < 400 exact gcds")
for m in range(1, 6):
    n = sum(74 * 7 ** (4 * i) for i in range(m))
    check(beta(n) == m and delta(n, 7) == 0, "deficiency family m = %d" % m)
    check(digit_carry(n, 7) == ([(4, 0), (3, 1), (1, 1), (0, 0)] * m)[:-1], "digits of family m = %d" % m)
print("  n = 74(1 + 7^4 + ... + 7^(4(m-1))): beta = m, beta* = 0, digits (4,0),(3,1),(1,1),(0,0) repeated, m <= 5")
print()

# ---------------------------------------------------------------- [3]
print("[3] Digit factorization modulo p and the local formulas (numerical sanity check)")
bad = 0
for p in (2, 3, 5, 7, 11, 13):
    for n in range(1, 70):
        for s in range(2, 8):
            prod = 1
            for x, b in digit_carry(n, p):
                prod = prod * ell_exact(s, x, b) % p
            bad += (H(s, n) - prod) % p != 0
print("  H_s(n) = prod ell_s(x_i,b_i) mod p for p <= 13, n < 70, 2 <= s <= 7: failures", bad)
check(bad == 0, "digit factorization sanity")
bad = 0
for x in range(0, 7):
    for b in (0, 1):
        for t in range(0, 5):
            bad += Z(t, x, 2 * x + b) != ell_exact(t + 2, x, b)
print("  Z_t(x,2x+b) = ell_{t+2}(x,b) for x < 7, t < 5: failures", bad)
check(bad == 0, "local chain identity")
bad = 0
for p in (3, 5, 7, 11, 13, 17, 19, 23):
    for x in range(p):
        for b in (0, 1):
            bad += ell_mod(p, 2 + p * (p - 1), x, b) != 1 or ell_mod(p, 2, x, b) != 1
print("  ell_2 = 1 and ell_{2+p(p-1)} = 1 mod p for all digit pairs, 3 <= p <= 23: failures", bad)
check(bad == 0, "third equality local values")
print()

# ---------------------------------------------------------------- [4]
print("[4] Exponent s = 10 at p = 7 and p = 13 (Theorem 2(b))")
for p, dist in ((7, (1, 0)), (13, (1, 1))):
    row = []
    for b in (0, 1):
        vals = [ell_mod(p, 10, x, b) for x in range(p)]
        row.append(vals)
        print("  p = %d, carry %d: ell_10(x,%d) mod %d for x = 0..%d:" % (p, b, b, p, p - 1), vals)
    zeros = [(x, b) for b in (0, 1) for x in range(p) if row[b][x] == 0]
    print("  zero entries:", zeros)
    check(zeros == [dist], "s = 10 table at p = %d" % p)
    y = 2 if p == 7 else 3
    check(pow(y, 3, p) == 1 and y % p != 1, "order three at p = %d" % p)
    for s in range(4, 200, 3):
        check(ell_mod(p, s, *dist) == 0, "distinguished factor vanishes, p = %d, s = %d" % (p, s))
print("  the distinguished factor (y^(s-1)-1)/(y-1) vanishes for s = 4, 7, ..., 199")
print()

# ---------------------------------------------------------------- [5]
print("[5] The prime 73")
P = 73
n0 = 164157502843
dc = digit_carry(n0, P)
print("  n0 =", n0, "; base-73 digits with incoming carries, units digit first:", dc)
check(dc == [(48, 0), (35, 1), (20, 0), (40, 0), (13, 1), (6, 0), (1, 0)], "digits of n0")
cert = {(48, 0): [40], (35, 1): [7, 13, 16, 19, 25, 31, 34, 37, 43, 49, 52, 55, 61, 67, 73],
        (20, 0): [58], (40, 0): [4], (13, 1): [70], (6, 0): [22], (1, 0): [10, 28, 46, 64]}
covered = []
nsums = 0
for (x, b), exps in cert.items():
    D = local_den(x, b)
    e = 1 if D % P == 0 else 0
    check(D % (P * P) != 0, "D has at most one factor 73")
    for s in exps:
        for s2 in ([s, s + 72] if e else [s]):
            T = sum(w * c ** s2 for w, c in local_terms(x, b))
            nsums += 1
            check(T % P ** (e + 1) == 0, "certificate (%d,%d) s = %d" % (x, b, s2))
            check(T % D == 0 and (T // D) % P == 0, "ell divisible by 73, (%d,%d) s = %d" % (x, b, s2))
        covered.append(s)
    print("  (x,b) = (%2d,%d), nu_73(D) = %d, exponents %s%s" % (x, b, e, exps, " and s+72" if e else ""))
check(sorted(covered) == list(range(4, 76, 3)), "certificate covers 4, 7, ..., 73")
print("  %d exact sums; the exponents listed are exactly 4, 7, ..., 73" % nsums)


def full_columns(p, x, b, cols):
    """Residues c mod p-1 (c = 1 mod 3) with ell_s(x,b) = 0 mod p for every s = c mod p-1, s >= 4."""
    D = local_den(x, b)
    e = 1 if D % p == 0 else 0
    terms = [(w, c) for w, c in local_terms(x, b)]
    out = set()
    for c0 in cols:
        s = c0
        while s < 4:
            s += p - 1
        m = p ** (e + 1)
        T0 = sum(w * pow(c, s, m) for w, c in terms) % m
        if e == 0:
            if T0 == 0:
                out.add(c0)
        else:
            T1 = sum(w * pow(c, s + p - 1, m) for w, c in terms) % m
            if T0 == 0 and T1 == 0:
                out.add(c0)
    return out


cols = [c for c in range(72) if c % 3 == 1]
fc = {(x, b): full_columns(P, x, b, cols) for x in range(P) for b in (0, 1)}
for xb in cert:
    check(set(s % 72 for s in cert[xb]) <= fc[xb], "certificate agrees with the column computation")
union = set()
for xb in dc:
    union |= fc[xb]
check(union == set(cols), "n0 covers all 24 residues mod 72")
critical = [4, 10, 16, 22, 40, 58, 70]
crit_sets = []
for c0 in critical:
    st = sorted(xb for xb in fc if c0 in fc[xb])
    crit_sets.append(st)
    print("  residue %2d mod 72 is covered in full only by the pairs %s" % (c0, st))
allc = [xb for st in crit_sets for xb in st]
check(len(allc) == len(set(allc)), "critical sets disjoint")
print("  these seven sets are pairwise disjoint, so a witness below 73^72 has at least 7 digits")
# enumerate the 7-digit witnesses: one pair from each critical set, in some order
from itertools import permutations, product
best, count = None, 0
for choice in product(*crit_sets):
    for perm in permutations(choice):
        b = 0
        ok = True
        for x, bb in perm:
            if bb != b:
                ok = False
                break
            b = (2 * x + bb) // P
        if not ok:
            continue
        u = set()
        for xb in perm:
            u |= fc[xb]
        if u != set(cols):
            continue
        count += 1
        n = sum(x * P ** i for i, (x, bb) in enumerate(perm))
        if best is None or n < best:
            best = n
print("  seven-digit witnesses: %d; the smallest is %d" % (count, best))
check(best == n0, "n0 is the smallest witness")
print()

# ---------------------------------------------------------------- [6]
print("[6] The ternary table at t = 4 (exponent s = 6)")


def word_values(word, p):
    return (sum(x * p ** i for i, (x, y) in enumerate(word)), sum(y * p ** i for i, (x, y) in enumerate(word)))


def W(word, p, t):
    """Block weights: Z(B) = sum over compositions of B into consecutive blocks of prod W."""
    memoZ = {}

    def z(w):
        w = tuple(w)
        if w not in memoZ:
            memoZ[w] = Z(t, *word_values(w, p))
        return memoZ[w]

    memoW = {}

    def wt(w):
        w = tuple(w)
        if w not in memoW:
            memoW[w] = z(w) - sum(wt(w[:i]) * z(w[i:]) for i in range(1, len(w)))
        return memoW[w]

    return z(word), wt(word)


singles = {(0, 0): 1, (0, 1): 1, (1, 2): 31, (1, 0): 1, (2, 1): 9, (2, 2): 109}
for xy, want in singles.items():
    got = Z(4, *xy)
    print("  Z_4%s = %d" % (str(xy), got))
    check(got == want, "Z_4 singleton %s" % (xy,))
words = [([(2, 1), (0, 1)], 3), ([(2, 1), (1, 0)], 12), ([(2, 1), (2, 2)], 12), ([(0, 0), (2, 1)], 0),
         ([(0, 1), (2, 1)], 0), ([(1, 2), (2, 1)], 0), ([(2, 1), (0, 1), (2, 1)], 0)]
for wd, want in words:
    z, w = W(wd, 3, 4)
    X, Y = word_values(wd, 3)
    print("  word %s: X = %d, Y = %d, Z_4 mod 27 = %d, W mod 27 = %d, nu_3(W) = %s"
          % (wd, X, Y, z % 27, w % 27, nu(w, 3)))
    check(w % 27 == want, "W table %s" % (wd,))
print()

# ---------------------------------------------------------------- [7]
print("[6b] Extra factors of 7 and 13 beyond the corrected divisor (Theorem 2(e))")


def words_check(p, u, c):
    """The sums of the lemma on the words m_a = u + p + a p^2, a != c, with the stated choice of a."""
    P, count, largest = p * (p - 1), 0, 0
    rows = {}
    for s0 in range(4, 4 + P, 3):
        a = 4 if s0 % p == 0 else c * (1 - pow(s0, p - 2, p)) % p
        check(a != c, "the excluded digit is never chosen")
        m = u + p + a * p * p
        if m not in rows:
            row = [1]
            for i in range(2 * m):
                row.append(row[-1] * (2 * m - i) // (i + 1))
            rows[m] = row
        row = rows[m]
        h, d = nu(row[m], p), delta(m, p)
        check(d == 1 + (p == 7 and a == 1) and h == (2 * a >= p) + (p == 13) and h + d + 1 <= 4, "carries and digits")
        for s in (s0, s0 + P):
            total = sum((-1) ** i * pow(b, s, p ** 4) for i, b in enumerate(row)) % p ** (h + d + 1)
            check(total == 0, "word %d at p = %d, s = %d" % (m, p, s))
            count += 1
        largest = max(largest, 2 * m)
    return count, largest


for p, u, c in ((7, 0, 3), (13, 7, 1)):
    print("  p = %d: %d sums divisible as required, rows of binomial coefficients up to %d" % ((p,) + words_check(p, u, c)))


def valuation_large(n, s, p, K):
    """nu_p(H_s(n)), capped at K, from the binomials C(2n, j) written as p^e times a unit modulo p^(K+9)."""
    M = p ** (K + 9)
    e, unit, total = 0, 1, 0
    central = None
    for j in range(2 * n + 1):
        if e * s < K + 9:
            total += (-1) ** j * p ** (e * s) * pow(unit, s, M)
        if j == n:
            central = e
        up, down = 2 * n - j, j + 1
        while up and up % p == 0:
            up //= p
            e += 1
        while down % p == 0:
            down //= p
            e -= 1
        unit = unit * up * pow(down, -1, M) % M if up else 0
    total %= M
    v = 0
    while v < K + 9 and total % p == 0:
        total //= p
        v += 1
    return min(v - central, K)


for a, b, s in ((4, 4, 4), (2, 5, 10), (4, 2, 7), (6, 2, 13)):
    n = 7 + 49 * a + 7 ** 4 * (7 + 49 * b)
    v = valuation_large(n, s, 7, 6)
    check(v >= delta(n, 7) + 1, "two words")
    print("  two words a = %d, %d: n = %d, beta*(n) = %d, nu_7(H_%d(n)) = %d" % (a, b, n, delta(n, 7), s, v))
print()

print("[7] Primes p = 1 mod 3 below 200: one exponent with every local factor a unit")


def all_units(p, s):
    return all(ell_mod(p, s, x, b) != 0 for x in range(p) for b in (0, 1))


first = {7: 6, 13: 6, 19: 18, 31: 30, 37: 6, 43: 6, 61: 24, 67: 18, 73: 6, 79: 42, 97: 90, 103: 102,
         109: 42, 127: 126, 139: 66, 151: 12, 157: 48, 163: 12, 181: 18, 193: 18, 199: 84}
second = {3: 4, 19: 34, 31: 28, 37: 22, 43: 82, 61: 22, 67: 16, 79: 10, 97: 4, 103: 4, 109: 4, 127: 76,
          139: 4, 151: 22, 157: 136, 163: 100, 181: 40, 193: 10, 199: 4}
primes = [p for p in range(2, 200) if all(p % q for q in range(2, p))]
check(sorted(first) == [p for p in primes if p % 3 == 1], "first-progression prime list")
check(sorted(second) == [3] + [p for p in primes if p % 3 == 1 and p not in (7, 13, 73)], "second list")
for p, s in sorted(first.items()):
    check(s % 3 == 0 and all_units(p, s), "first progression p = %d, s = %d" % (p, s))
for p, s in sorted(second.items()):
    check(s % 3 == 1 and all_units(p, s), "second progression p = %d, s = %d" % (p, s))
print("  exponents 3r :", " ".join("%d:%d" % kv for kv in sorted(first.items())))
print("  exponents 3r+1:", " ".join("%d:%d" % kv for kv in sorted(second.items())))
print("  each listed exponent gives a unit local factor for all 2p pairs (x,b)")
print()

# ---------------------------------------------------------------- [8]
print("[8] Sanity checks of the theorems for small n (not used in any proof)")


def H_mod(s, n, p, k):
    """H_s(n) mod p^k."""
    c = comb(2 * n, n)
    e = nu(c, p)
    m = p ** (k + e)
    T = sum((-1) ** (j % 2) * pow(comb(2 * n, n + j), s, m) for j in range(-n, n + 1)) % m
    assert T % p ** e == 0
    return (T // p ** e) * pow(c // p ** e, -1, p ** k) % p ** k


bad = 0
for n in range(1, 300):
    for s in (4, 7, 10, 13):
        for p in (7, 13):
            d = delta(n, p)
            bad += H_mod(s, n, p, d + 1) % p ** d != 0
print("  p^delta_p(n) divides H_s(n), p in {7,13}, s in {4,7,10,13}, n < 300: failures", bad)
check(bad == 0, "corrected lower bound sanity")
bad = 0
for l in range(1, 5):
    X = (7 ** l - 1) // 6
    for s in (4, 7, 10, 13):
        bad += H_mod(s, X, 7, l) != 0
print("  7^l divides H_s((1...1)_7) for l <= 4, s in {4,7,10,13}: failures", bad)
check(bad == 0, "pure runs")
bad = 0
for n in range(1, 300):
    a = alpha(n)
    h = H_mod(6, n, 3, a + 1)
    bad += h != 3 ** a
    for s in (3, 9, 12):
        bad += H_mod(s, n, 3, a) != 0
print("  H_6(n) = 3^alpha(n) mod 3^(alpha(n)+1) and 3^alpha(n) | H_3r(n), r <= 4, n < 300: failures", bad)
check(bad == 0, "ternary sanity")
bad = 0
for n in range(1, 120):
    for p in (2, 3, 5, 7, 11, 13):
        for h in (1, 2, 3):
            bad += H_mod(2 + h * p * (p - 1), n, p, 1) != 1
print("  H_{2+hp(p-1)}(n) = 1 mod p for p <= 13, h <= 3, n < 120: failures", bad)
check(bad == 0, "third equality sanity")
print()
print("FAILURES:", len(FAILURES))
print("ALL CHECKS PASSED" if not FAILURES else "SOME CHECKS FAILED")
sys.exit(1 if FAILURES else 0)
