"""Exact checks for Conjectures 7.2, 7.3 and 7.4 of Guo and Zeng (arXiv:0909.0307).

Standard library only, Python 3.9 or later. Every decision uses exact integers.
Run: python3 -I verify.py > actual.txt && diff -u verification.txt actual.txt
"""
from math import comb, factorial

if not __debug__:
    raise RuntimeError("run without -O: the checks use assert")

NMAX = 300


def catalan_row(n):
    """B_{n,k} = (k/n) C(2n, n-k) for 0 <= k <= n, with the division checked."""
    row = [0]
    for k in range(1, n + 1):
        x = k * comb(2 * n, n - k)
        assert x % n == 0
        row.append(x // n)
    return row


def v2(x):
    assert x != 0
    return (x & -x).bit_length() - 1


def is_2a_minus_2b(n):
    """n = 2^a - 2^b with 0 <= b < a."""
    while n % 2 == 0:
        n //= 2
    return n > 0 and (n & (n + 1)) == 0


def is_2a_minus_1(n):
    return n > 0 and (n & (n + 1)) == 0


def is_2a_plus_1(n):
    return n >= 2 and ((n - 1) & (n - 2)) == 0


def bits(x):
    return {i for i in range(x.bit_length()) if (x >> i) & 1}


def ecoef(R, umax):
    """e_0(u) = [u != 0]; e_{R+1}(u) = u^2 e_R(u) - u(u-1) e_R(u-1)."""
    e = [0] + [1] * umax
    for _ in range(R):
        e = [0] + [u * u * e[u] - u * (u - 1) * e[u - 1] for u in range(1, umax + 1)]
    return e


def chain(n, R, t):
    """G_0(z) = sum_u C(z,u) C(n,u) u e_R(u); G_{s+1}(z) = sum_u C(z,u) C(2n,n-u) G_s(u)."""
    e = ecoef(R, n)
    G = [sum(comb(z, u) * comb(n, u) * u * e[u] for u in range(z + 1)) for z in range(n + 1)]
    out = [G]
    for _ in range(t):
        G = [sum(comb(z, u) * comb(2 * n, n - u) * G[u] for u in range(z + 1)) for z in range(n + 1)]
        out.append(G)
    return out


print("Guo and Zeng, arXiv:0909.0307, Section 7: exact checks")

# 1. The three statements for 1 <= n <= NMAX.
cases = {"7.2": 0, "7.4": 0, "7.3": 0}
printed_fail = []
quotients = {}
for n in range(1, NMAX + 1):
    D = comb(2 * n, n)
    H = comb(2 * n - 1, n)
    assert D == 2 * H
    B = catalan_row(n)
    powers = {1: B}
    for e in range(2, 8):
        powers[e] = [B[k] * powers[e - 1][k] for k in range(n + 1)]

    def S(m, p):
        return sum(k ** m * powers[p][k] for k in range(1, n + 1))

    for r in (1, 2, 3):
        s = S(0, 2 * r + 1)
        assert s % H == 0
        assert ((s - H) % D == 0) == is_2a_minus_2b(n), ("7.2", n, r)
        quotients[(0, 2 * r + 1, n)] = s // H
        cases["7.2"] += 1
    for r in (1, 2, 3):
        for sp in (1, 2, 3):
            s = S(2 * r, 2 * sp + 1)
            assert s % H == 0
            target = H if is_2a_minus_1(n) else 0
            assert (s - target) % D == 0, ("7.4", n, r, sp)
            quotients[(2 * r, 2 * sp + 1, n)] = s // H
            cases["7.4"] += 1
    for sp in (1, 2, 3):
        for r in (0, 1, 2):
            s = S(2 * r + 1, 2 * sp)
            assert s % H == 0
            quotients[(2 * r + 1, 2 * sp, n)] = s // H
            if n < 4 ** sp - 1:
                continue
            cases["7.3"] += 1
            special = n == 4 ** sp - 1 or is_2a_plus_1(n)
            printed = (s - (H * 4 ** (sp - 1) if special else 0)) % (D * 4 ** (sp - 1)) == 0
            corrected = (s - (H * 2 ** (2 * sp - 1) if special else 0)) % (D * 2 ** (2 * sp - 1)) == 0
            assert corrected, ("corrected 7.3", n, r, sp)
            if not printed:
                assert special
                printed_fail.append((n, r, sp))
print("n <= %d: 7.2 holds in %d cases (r = 1, 2, 3)" % (NMAX, cases["7.2"]))
print("n <= %d: 7.4 holds in %d cases (r, s = 1, 2, 3)" % (NMAX, cases["7.4"]))
print("n <= %d: corrected 7.3 holds in %d cases (r = 0, 1, 2; s = 1, 2, 3; n >= 4^s - 1)"
      % (NMAX, cases["7.3"]))
print("C(2n-1, n) divides every sum computed (all n <= %d)" % NMAX)
for sp in (1, 2, 3):
    ns = sorted({n for (n, r, s_) in printed_fail if s_ == sp})
    every_r = all((n, r, sp) in printed_fail for n in ns for r in (0, 1, 2))
    print("printed 7.3 fails for s = %d at n in %s, for every r tested: %s" % (sp, ns, every_r))
    special = [n for n in range(4 ** sp - 1, NMAX + 1) if n == 4 ** sp - 1 or is_2a_plus_1(n)]
    assert ns == special
print("so the printed 7.3 fails exactly at the special n, and nowhere else, in this range")

# 2. The smallest counterexample to the printed 7.3.
B3 = catalan_row(3)
s3 = sum(k * B3[k] ** 2 for k in range(1, 4))
print("n = 3, r = 0, s = 1: B_{3,k} =", B3[1:], " sum k B^2 =", s3, " C(6,3) =", comb(6, 3),
      " residue", s3 % comb(6, 3), "(printed 7.3 predicts", comb(5, 3), ")")
assert (B3[1:], s3, s3 % 20) == ([5, 4, 1], 60, 0)

# 3. 2-adic valuation of Q = 2S/C(2n,n) for the 7.3 sums at n = 2^a - 1 and n = 2^a + 1.
for sp in (1, 2, 3):
    for r in (0, 1, 2):
        mers = [v2(quotients[(2 * r + 1, 2 * sp, 2 ** a - 1)]) for a in range(2, 9)]
        ferm = [v2(quotients[(2 * r + 1, 2 * sp, 2 ** a + 1)]) for a in range(1, 9)
                if 2 ** a + 1 >= 4 ** sp - 1]
        assert mers == list(range(1, 8))
        assert set(ferm) == {2 * sp - 1}
print("v2(Q) = a - 1 at n = 2^a - 1 (a = 2..8) and v2(Q) = 2s - 1 at n = 2^a + 1 >= 4^s - 1,"
      " for s = 1, 2, 3 and r = 0, 1, 2")

# 4. Inner sums: v!^2 h_R(v+1) = (2v+1)! e_R(v+1), and u e_R(u) = u mod 2.
cnt_inner = 0
for R in range(7):
    e = ecoef(R, 26)
    for v in range(25):
        h = sum(k ** (2 * R + 1) * comb(2 * v + 2, v + 1 - k) for k in range(v + 2))
        assert factorial(v) ** 2 * h == factorial(2 * v + 1) * e[v + 1]
        cnt_inner += 1
    assert all((u * e[u] - u) % 2 == 0 for u in range(27))
print("Lemma (inner sums) checked in %d cases (R <= 6, v <= 24)" % cnt_inner)

# 5. Chain identity: 2 n^p sum_k k^m B^p = C(2n,n) G_{p-2}(n), m + p odd.
cnt = 0
for n in range(1, 21):
    B = catalan_row(n)
    for m in range(0, 7):
        for p in range(2, 8):
            if (m + p) % 2 == 0:
                continue
            R = (m + p - 1) // 2
            G = chain(n, R, p - 2)[p - 2][n]
            s = sum(k ** m * B[k] ** p for k in range(1, n + 1))
            assert 2 * n ** p * s == comb(2 * n, n) * G
            cnt += 1
print("Chain identity checked in %d cases (n <= 20, m <= 6, p <= 7)" % cnt)

# 6. Chain sums modulo two: G_t(z) = [0 in Z] t^{|Z \ {0}|} [t = 0 or S \ {0} in bits(2n)].
cnt = 0
for n in range(1, 64):
    S_ = bits(n)
    Bb = bits(2 * n)
    for R in (0, 1, 3):
        Gs = chain(n, R, 5)
        for t in range(6):
            for z in range(n + 1):
                Z = bits(z)
                if not Z <= S_:
                    continue
                pred = (0 in Z) * (t ** len(Z - {0})) * (t == 0 or (S_ - {0}) <= Bb)
                assert (Gs[t][z] - pred) % 2 == 0
                cnt += 1
print("Lemma (chain sums mod 2) checked in %d cases (n < 64, R in {0, 1, 3}, t <= 5)" % cnt)

# 7. Even n: Q(2n') = Q(n') mod 2 when m = 0, Q(2n') even when m >= 1.
cnt = 0
for (m, p, n), Q in quotients.items():
    if n % 2 == 0:
        if m == 0:
            assert (Q - quotients[(m, p, n // 2)]) % 2 == 0
        else:
            assert Q % 2 == 0
        cnt += 1
print("Even-n reduction checked in %d cases (n <= %d)" % (cnt, NMAX))

# 8. The case p = 2: Q = sum_j C(N,j)^2 f_r(j+1), f_r(u) = 2u - 1 mod 4 for r >= 1,
#    sum_j C(N,j)^2 (2j+1) = (N+1) C(2N,N), and Q = 2 [N a power of two] mod 4 for N >= 2.
cnt_p2 = 0
for r in range(6):
    f = [1] * 302
    for _ in range(r):
        f = [0] + [u * u * f[u] - (u - 1) ** 2 * f[u - 1] for u in range(1, 302)]
    if r >= 1:
        assert all((f[u] - (2 * u - 1)) % 4 == 0 for u in range(1, 302))
    for N in range(0, 200):
        n = N + 1
        Q = sum(comb(N, j) ** 2 * f[j + 1] for j in range(N + 1))
        if r <= 2:
            assert Q == quotients[(2 * r + 1, 2, n)]
        assert sum(comb(N, j) ** 2 * (2 * j + 1) for j in range(N + 1)) == (N + 1) * comb(2 * N, N)
        if N >= 2:
            pw = N & (N - 1) == 0
            assert (Q - (2 if pw else 0)) % 4 == 0
        cnt_p2 += 1
print("Case p = 2 checked in %d cases (r <= 5, n <= 200)" % cnt_p2)

# 9. The q-analogue used for even n (Guo and Wang, Theorem 1.3 with j = 0), n <= 12.


def pmul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                out[i + j] += x * y
    return out


def pdivexact(a, b):
    a = a[:]
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    db = len(b) - 1
    assert b[-1] == 1
    q = [0] * max(len(a) - db, 1)
    for i in range(len(a) - 1, db - 1, -1):
        c = a[i]
        q[i - db] = c
        for j in range(db + 1):
            a[i - db + j] -= c * b[j]
    assert all(x == 0 for x in a), "inexact division"
    return q


def qint(k):
    return [1] * k


def qbinom(M, K):
    if K < 0 or K > M:
        return [0]
    num, den = [1], [1]
    for i in range(1, K + 1):
        num = pmul(num, qint(M - K + i))
        den = pmul(den, qint(i))
    return pdivexact(num, den)


def peval(a, x):
    return sum(c * x ** i for i, c in enumerate(a))


cnt = 0
for n in range(1, 13):
    Dq = qbinom(2 * n, n)
    Bq = [None] + [pdivexact(pmul(qint(k), qbinom(2 * n, n - k)), qint(n)) for k in range(1, n + 1)]
    for (m, p) in [(0, 3), (0, 5), (2, 3), (4, 3), (1, 2), (3, 2), (1, 4)]:
        c = (m + p + 1) // 2
        shift = c * n
        num = [0]
        for k in range(1, n + 1):
            term = [0] * (shift - c * k) + pmul([1] + [0] * (k - 1) + [1], [1])
            for _ in range(m):
                term = pmul(term, qint(k))
            for _ in range(p):
                term = pmul(term, Bq[k])
            num = num + [0] * (len(term) - len(num))
            for i, x in enumerate(term):
                num[i] += x
        P = pdivexact(num, Dq)
        Q = quotients[(m, p, n)]
        assert peval(P, 1) == Q
        if n % 2 == 0:
            Pm = peval(P, -1) * (-1) ** shift
            if m == 0:
                assert Pm == quotients[(m, p, n // 2)]
            else:
                assert Pm == 0
        cnt += 1
print("q-analogue: exact division by [2n,n] with P(1) = Q and the value at q = -1 checked in %d cases"
      " (n <= 12)" % cnt)
print("all checks passed")
