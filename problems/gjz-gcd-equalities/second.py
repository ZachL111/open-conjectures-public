"""Second, separately written check of the finite computations in main.tex.

It shares no code with verify.py and uses different methods where possible:
binomial coefficients come from Pascal rows, the digit statistics are read with regular
expressions on digit strings, local factors come from the chain matrix (M^t 1)_0 over F_p,
the ternary block weights come from the multinomial form of the chain sum, and the
73 witnesses are counted by a memoized search from the leading digit down.
Standard library only, exact integers only. Python 3.9 or later.
Run:  python3 -I second.py
"""
from functools import lru_cache
from math import gcd
import re
import sys
from itertools import combinations_with_replacement, permutations

bad = []


def need(c, msg):
    if not c:
        bad.append(msg)
        print("  FAILED:", msg)


def pascal(N, mod=None):
    rows = [[1]]
    for n in range(1, N + 1):
        prev = rows[-1]
        row = [1] + [prev[k - 1] + prev[k] for k in range(1, n)] + [1]
        if mod:
            row = [v % mod for v in row]
        rows.append(row)
    return rows


def to_base(n, b):
    sym = "0123456789abcdefghijklmnopqrstuvwxyz"
    s = ""
    while n:
        s = sym[n % b] + s
        n //= b
    return s or "0"


def beta_re(n):
    return len(re.findall(r"1(?![456])", to_base(n, 7)))


def gamma_re(n):
    return len(re.findall(r"1(?=6*[789abc])", to_base(n, 13)))


def alpha_re(n):
    return sum(1 for blk in to_base(n, 3).split("0") if "2" in blk)


print("[A] n = 74 from a Pascal row")
row = pascal(148)[148]
S4 = sum((-1) ** abs(k) * row[74 + k] ** 4 for k in range(-74, 75))
C = row[74]
need(S4 % C == 0, "integrality")
h = S4 // C
print("  H_4(74) has %d digits, last six digits %06d, residue mod 7 = %d" % (len(str(h)), h % 10 ** 6, h % 7))
need(h % 7 == 5, "H_4(74) mod 7")
need((beta_re(74), gamma_re(74)) == (1, 0), "statistics at 74")
need([alpha_re(185), alpha_re(1640), beta_re(2480), beta_re(400), gamma_re(3296), gamma_re(97110800)]
     == [2, 4, 1, 4, 1, 4], "paper examples")
print("  beta(74) = 1, gamma(74) = 0; the six printed examples agree")
print()


def prefix_checks():
    """Build even Pascal rows by convolution and use symmetry to pair opposite k."""
    row = [1]
    exceptions = []
    max_first = max_second = 0
    for n in range(1, 400):
        # Multiply by (1 + x)^2. Only the columns up to the centre are needed below.
        v = [0, 0] + row + [0, 0]
        row = [v[i] + 2 * v[i + 1] + v[i + 2] for i in range(2 * n + 1)]
        mid = row[n]

        def h(s):
            total = mid ** s + 2 * sum((-1 if (n - j) % 2 else 1) * c ** s
                                       for j, c in enumerate(row[:n]))
            q, rem = divmod(total, mid)
            need(rem == 0, "nonintegral normalized sum at n=%d, s=%d" % (n, s))
            return q

        first = 3 ** alpha_re(n)
        # A carry enters a 1 exactly if the less significant digits start with 3*[456].
        corrected = len(re.findall(r"1(?!3*[456])", to_base(n, 7)))
        second = 7 ** corrected * 13 ** gamma_re(n)
        if corrected != beta_re(n):
            exceptions.append(n)
            need(h(4) % 7 != 0, "expected a counterexample at n=%d" % n)
        for offset, target, length in ((0, first, 6), (1, second, 7 if n in exceptions else 5)):
            g, hit = 0, None
            for r in range(1, length + 1):
                g = gcd(g, h(3 * r + offset))
                if g == target and hit is None:
                    hit = r
            need(g == target, "prefix gcd at n=%d, offset=%d" % (n, offset))
            if offset == 0:
                max_first = max(max_first, hit or 0)
            elif n not in exceptions:
                max_second = max(max_second, hit or 0)
    need(exceptions == [74, 75, 76] and (max_first, max_second) == (6, 5), "prefix bounds")
    print("  399 rows, first progression through R = %d, second through R = %d" % (max_first, max_second))
    print("  second progression through R = 7 at", exceptions, "gives the corrected gcd")


prefix_checks()
print()


def local_matrix(x, y, p):
    w = min(x, y) + 1
    bn = pascal(p)
    return [[(bn[x - a][c - a] * bn[y][c]) % p if a <= c else 0 for c in range(w)] for a in range(w)]


def chain_values(x, y, p, tmax):
    """[(M^t 1)_0 mod p for t = 0..tmax]: the local factor Z_t(x,y) mod p."""
    M = local_matrix(x, y, p)
    w = len(M)
    v = [1] * w
    out = [v[0]]
    for _ in range(tmax):
        v = [sum(M[a][c] * v[c] for c in range(a, w)) % p for a in range(w)]
        out.append(v[0])
    return out


print("[B] s = 10 tables at 7 and 13 from chain matrices")
for p, dist in ((7, (1, 2)), (13, (1, 3))):
    zeros = []
    for x in range(p):
        for b in (0, 1):
            y = (2 * x + b) % p
            if chain_values(x, y, p, 8)[8] == 0:
                zeros.append((x, y))
    print("  p = %d: digit pairs (x, y) with Z_8(x,y) = 0 mod p: %s" % (p, zeros))
    need(zeros == [dist], "s = 10 at p = %d" % p)
    vals = chain_values(dist[0], dist[1], p, 200)
    need(all(vals[t] == 0 for t in range(2, 200, 3)), "distinguished pair vanishes")
for p in (3, 5, 7, 11, 13, 17):
    ok = True
    for x in range(p):
        for b in (0, 1):
            y = (2 * x + b) % p
            vals = chain_values(x, y, p, p * (p - 1))
            ok &= vals[0] == 1 and vals[p * (p - 1)] == 1
    need(ok, "M^(p(p-1)) acts as identity on the start vector, p = %d" % p)
print("  third equality: (M^(p(p-1)) 1)_0 = 1 for every digit pair, p <= 17")
print()

print("[C] the prime 73")
p = 73
n0 = 164157502843
digs, carries, n, b = [], [], n0, 0
while n:
    digs.append(n % p)
    carries.append(b)
    b = (2 * (n % p) + b) // p
    n //= p
pairs = [(x, (2 * x + c) % p) for x, c in zip(digs, carries)]
print("  digits of n0 (units first):", digs, "carries:", carries)
period = p * (p - 1)
killed = set()
at_four = []
for x, y in pairs:
    vals = chain_values(x, y, p, period + 2)
    at_four.append(vals[2])  # t = s - 2
    for t in range(period):
        if vals[t] == 0:
            killed.add(t)
    need(vals[period] == vals[0] and vals[period + 1] == vals[1], "period")
need(at_four == [11, 71, 32, 0, 56, 64, 7], "residues at s = 4")
print("  seven residues at s = 4, units digit first:", at_four)
need(all(t in killed for t in range(2, period, 3)), "n0 covers every t = 2 mod 3")
print("  all %d classes t = 2 mod 3 modulo %d are zeros of some local factor of n0"
      % (len(range(2, period, 3)), period))
# zero sets of all 146 pairs on the 1752 classes s = 1 mod 3 modulo 5256, from T_s mod 73^2
rows = pascal(2 * p, p * p)
P2 = p * p
reps = [s for s in range(4, 4 + period) if s % 3 == 1]
fullmask, partial_ok = {}, True


def fact_val(m, q):
    v = 0
    while m:
        m //= q
        v += m
    return v


for x in range(p):
    for b in (0, 1):
        v = 2 * x + b
        e = fact_val(v, p) - 2 * fact_val(x, p)
        if b == 0:
            terms = [((-1) ** abs(k), rows[v][x - k]) for k in range(-x, x + 1)]
        else:
            terms = [((-1) ** k * (2 * k + 1), rows[v][x - k]) for k in range(x + 1)]
        zero = set()
        for s in reps:
            T = sum(wt * pow(c, s, P2) for wt, c in terms) % P2
            if T % p ** (e + 1) == 0:
                zero.add(s)
        col = {}
        for s in zero:
            col.setdefault(s % 72, []).append(s)
        mask = 0
        for c0, lst in col.items():
            if len(lst) == 73:
                mask |= 1 << (c0 // 3)
            elif len(lst) > 1:
                partial_ok = False
        fullmask[(x, b)] = mask
need(partial_ok, "a column not fully covered has at most one zero")
print("  for every pair, a residue mod 72 is either covered in full or in at most one of its 73 classes")
ALL = (1 << 24) - 1


# These seven columns have pairwise disjoint sets of full covers. Check that fact
# directly before using it to bound the number of digits needed by a partial word.
required = sum(1 << (c // 3) for c in (4, 10, 16, 22, 40, 58, 70))
need(all(bin(mask & required).count("1") <= 1 for mask in fullmask.values()), "disjoint covers")


def search(length):
    """Count all witnesses and minimize their value over every consistent carry path."""
    @lru_cache(None)
    def suffix(i, carry_out, mask):
        # The carry into the units digit is zero. All columns must be covered.
        if i < 0:
            return (1, 0) if carry_out == 0 and mask == ALL else (0, None)
        if bin(required & ~mask).count("1") > i + 1:
            return 0, None
        total, least = 0, None
        for x in range(1 if i == length - 1 else 0, p):
            for b in (0, 1):
                if (2 * x + b) // p != carry_out:
                    continue
                count, lower = suffix(i - 1, b, mask | fullmask[x, b])
                if count:
                    total += count
                    value = x * p ** i + lower
                    if least is None or value < least:
                        least = value
        return total, least

    # Different leading carries give disjoint sets of integers.
    results = [suffix(length - 1, carry, 0) for carry in (0, 1)]
    return sum(count for count, _ in results), min((v for count, v in results if count), default=None)


outcomes = []
for length in range(1, 8):
    count, least = search(length)
    outcomes.append((count, least))
    print("  length %d: %d witnesses, smallest %s" % (length, count, least))
need(outcomes == [(0, None)] * 6 + [(3648, n0)], "full count and minimum at 73")
print()

print("[D] ternary block weights from the multinomial form")


def fac(m):
    r = 1
    for i in range(2, m + 1):
        r *= i
    return r


def Z_multi(t, X, Y):
    total = 0
    bn = pascal(max(Y, 1))
    for cuts in combinations_with_replacement(range(X + 1), t):
        cs = list(cuts)
        if cs and cs[-1] > Y:
            continue
        d = [cs[0] if cs else X] + [cs[i] - cs[i - 1] for i in range(1, len(cs))] + ([X - cs[-1]] if cs else [])
        if not cs:
            d = [X]
        mult = fac(X)
        for di in d:
            mult //= fac(di)
        prod = mult
        for c in cs:
            prod *= bn[Y][c]
        total += prod
    return total


def blockW(word, t):
    def val(w):
        return (sum(a * 3 ** i for i, (a, _) in enumerate(w)), sum(c * 3 ** i for i, (_, c) in enumerate(w)))
    if len(word) == 1:
        return Z_multi(t, *val(word))
    tot = Z_multi(t, *val(word))
    # subtract every composition with at least two parts
    n = len(word)
    for mask in range(1, 2 ** (n - 1)):
        cuts = [i + 1 for i in range(n - 1) if mask >> i & 1]
        parts = [word[a:b] for a, b in zip([0] + cuts, cuts + [n])]
        prod = 1
        for part in parts:
            prod *= blockW(part, t)
        tot -= prod
    return tot


need([Z_multi(4, x, y) for x, y in [(0, 0), (0, 1), (1, 2), (1, 0), (2, 1), (2, 2)]] == [1, 1, 31, 1, 9, 109],
     "singletons")
tab = {}
for wd in [((2, 1), (0, 1)), ((2, 1), (1, 0)), ((2, 1), (2, 2)), ((0, 0), (2, 1)), ((0, 1), (2, 1)),
           ((1, 2), (2, 1)), ((2, 1), (0, 1), (2, 1))]:
    tab[wd] = blockW(list(wd), 4) % 27
print("  Z_4 singletons 1, 1, 31, 1, 9, 109; W mod 27:", list(tab.values()))
need(list(tab.values()) == [3, 12, 12, 0, 0, 0, 0], "ternary W table")
print()

print("[E] exponents with every local factor a unit, from Pascal rows modulo p^2")
first = {7: 6, 13: 6, 19: 18, 31: 30, 37: 6, 43: 6, 61: 24, 67: 18, 73: 6, 79: 42, 97: 90, 103: 102,
         109: 42, 127: 126, 139: 66, 151: 12, 157: 48, 163: 12, 181: 18, 193: 18, 199: 84}
second = {3: 4, 19: 34, 31: 28, 37: 22, 43: 82, 61: 22, 67: 16, 79: 10, 97: 4, 103: 4, 109: 4, 127: 76,
          139: 4, 151: 22, 157: 136, 163: 100, 181: 40, 193: 10, 199: 4}


def units_everywhere(q, s):
    m = q * q
    rws = pascal(2 * q, m)
    for x in range(q):
        for b in (0, 1):
            v = 2 * x + b
            e = fact_val(v, q) - 2 * fact_val(x, q)
            if b == 0:
                T = sum((-1) ** abs(k) * pow(rws[v][x - k], s, m) for k in range(-x, x + 1))
            else:
                T = sum((-1) ** k * (2 * k + 1) * pow(rws[v][x - k], s, m) for k in range(x + 1))
            if T % q ** (e + 1) == 0:
                return False
    return True


for q, s in sorted(first.items()):
    need(units_everywhere(q, s), "first progression %d" % q)
for q, s in sorted(second.items()):
    need(units_everywhere(q, s), "second progression %d" % q)
for q in (7, 13, 73):
    need(all(not units_everywhere(q, s) for s in range(4, 4 + q * (q - 1), 3)) if q < 73 else True,
         "no single exponent at %d" % q)
print("  %d exponents for the first progression and %d for the second confirmed;" % (len(first), len(second)))
print("  at 7 and 13 no exponent s = 1 mod 3 makes every local factor a unit")
print()
# Extra factors of 7 and 13. For every exponent s = 1 mod 3 in two periods, search all words u1a0 (units first) for one
# whose normalized sum has one more factor p than it has distinguished digits. Pascal rows modulo p^4 only.
def extra_words(p, u, skip):
    period = p * (p - 1)
    good = {}
    for a in range(p):
        if a == skip:
            continue
        m = u + p + a * p * p
        row = [1]
        for _ in range(2 * m):                                           # one Pascal row modulo p^4
            row = [1] + [(x + y) % p ** 4 for x, y in zip(row, row[1:])] + [1]
        carries = fact_val(2 * m, p) - 2 * fact_val(m, p)                # Legendre's formula
        if p == 7:
            dist = 1 + (a == 1)
        else:
            dist = 1
        k = carries + dist + 1
        need(k <= 4, "modulus large enough at %d" % m)
        for s in range(4, 4 + 2 * period, 3):
            v = 0
            for i, b in enumerate(row):
                v += pow(b, s, p ** 4) if i % 2 == 0 else -pow(b, s, p ** 4)
            if v % p ** k == 0:
                good.setdefault(s, set()).add(a)
    classes = [s for s in range(4, 4 + period, 3)]
    for s in classes:
        both = good.get(s, set()) & good.get(s + period, set())
        need(both, "class %d at p = %d has no word" % (s, p))
    return len(classes)


for p, u, skip in ((7, 0, 3), (13, 7, 1)):
    print("words u1a0 at p = %d cover all %d classes of s with one extra factor" % (p, extra_words(p, u, skip)))

print("second.py:", "ALL CHECKS PASSED" if not bad else "FAILED %d" % len(bad))
sys.exit(1 if bad else 0)
