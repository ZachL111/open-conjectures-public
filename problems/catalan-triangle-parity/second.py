"""Second, separately written check for the Guo-Zeng Catalan triangle conjectures 7.2-7.4.

Standard library only, Python 3.9 or later, exact integers. Binomials come from Pascal rows built
by addition, B_{n,k} = C(2n-1, n-k) - C(2n-1, n-k-1), and parities are read from 2-adic
valuations. Chains are enumerated one by one for small n.
Run: python3 -I second.py > actual.txt && diff -u second.txt actual.txt
"""

if not __debug__:
    raise RuntimeError("run without -O: the checks use assert")

NMAX = 220
VMAX = 420  # range of the valuation check; s = 4 only starts at n = 4^4 - 1 = 255
ROWS = [[1]]
for _ in range(2 * VMAX + 2):
    prev = ROWS[-1]
    ROWS.append([1] + [prev[i] + prev[i + 1] for i in range(len(prev) - 1)] + [1])


def C(a, b):
    if b < 0 or b > a:
        return 0
    return ROWS[a][b]


def val2(x):
    c = 0
    while x % 2 == 0:
        x //= 2
        c += 1
    return c


def odd_part(n):
    while n % 2 == 0:
        n //= 2
    return n


def all_ones(n):
    return n >= 1 and bin(n)[2:] == "1" * n.bit_length()


print("Second check, Guo-Zeng Section 7")

# Quotient parities from valuations: Q = S / C(2n-1,n) is odd iff v2(S) = v2(C(2n-1,n)).
PAIRS = [(0, 3), (0, 5), (0, 7), (2, 3), (2, 5), (4, 3), (6, 7), (1, 2), (3, 2), (1, 4), (5, 4), (1, 6)]
for n in range(1, NMAX + 1):
    H = C(2 * n - 1, n)
    B = [C(2 * n - 1, n - k) - C(2 * n - 1, n - k - 1) for k in range(n + 1)]
    assert B[0] == 0 and all(b > 0 for b in B[1:])
    for (m, p) in PAIRS:
        S = sum(k ** m * B[k] ** p for k in range(1, n + 1))
        assert S % H == 0
        odd = val2(S) == val2(H)
        if p % 2 == 1 and m == 0:
            assert odd == all_ones(odd_part(n)), (m, p, n)
        elif p % 2 == 1:
            assert odd == all_ones(n), (m, p, n)
        else:
            assert odd == (n == 1), (m, p, n)
print("n <= %d, %d pairs (m, p): quotient parity = rule (m = 0: odd part 2^c - 1; m even >= 2: n = 2^a - 1;"
      " p even: n = 1)" % (NMAX, len(PAIRS)))

# The 2-adic valuation of Q for the 7.3 sums, against the corrected statement.
cases, slack = {}, {}  # (s, special?) -> number of sums tested; s -> least v2(Q) - 2s off the special n
for n in range(3, VMAX + 1):
    H = C(2 * n - 1, n)
    B = [C(2 * n - 1, n - k) - C(2 * n - 1, n - k - 1) for k in range(n + 1)]
    for s in (1, 2, 3, 4):
        if n < 4 ** s - 1:
            continue
        special = n == 4 ** s - 1 or (n >= 2 and val2(n - 1) == (n - 1).bit_length() - 1)
        for r in (0, 1, 3):
            S = sum(k ** (2 * r + 1) * B[k] ** (2 * s) for k in range(1, n + 1))
            assert S % H == 0, (n, r, s)
            vq = val2(S) - val2(H)
            cases[s, special] = cases.get((s, special), 0) + 1
            if special:
                assert vq == 2 * s - 1, (n, r, s, vq)
            else:
                assert vq >= 2 * s, (n, r, s, vq)
                slack[s] = min(slack.get(s, vq - 2 * s), vq - 2 * s)
for s in (1, 2, 3, 4):
    assert cases[s, True] > 0 and cases[s, False] > 0
    print("s = %d, %d <= n <= %d, r in {0, 1, 3}: v2(Q) = 2s - 1 in %d special cases, >= 2s in %d others (least excess %d)"
          % (s, 4 ** s - 1, VMAX, cases[s, True], cases[s, False], slack[s]))

# Chains, enumerated. For odd n and t >= 1 the number of chains n = z_0 >= z_1 >= ... >= z_t
# with C(z_{i-1}, z_i) C(2n, n - z_i) odd for i = 1..t and z_t = 1 has the parity of G_t(n).


def subsets_of(z):
    """All u with the binary digits of u among those of z."""
    out = [0]
    for i in range(z.bit_length()):
        if (z >> i) & 1:
            out += [u + (1 << i) for u in out]
    return out


def odd_chains(n, t):
    count = {n: 1}
    for _ in range(t):
        new = {}
        for z, c in count.items():
            for u in subsets_of(z):
                if C(2 * n, n - u) % 2 == 1:
                    new[u] = new.get(u, 0) + c
        count = new
    return count.get(1, 0)


for n in range(1, 64, 2):
    S_bits = n.bit_length()
    for t in range(1, 6):
        c = odd_chains(n, t)
        if all_ones(n):
            assert c == t ** (S_bits - 1)
        else:
            assert c == 0
print("odd n < 64, t <= 5: odd chains ending at 1 number t^(|bits(n)|-1) if n = 2^a - 1, else 0")

# The smallest failure of the printed 7.3 and the first ones for s = 2, 3.
for (n, s) in [(3, 1), (15, 2), (17, 2), (63, 3), (65, 3)]:
    H = C(2 * n - 1, n)
    D = C(2 * n, n)
    B = [C(2 * n - 1, n - k) - C(2 * n - 1, n - k - 1) for k in range(n + 1)]
    S = sum(k * B[k] ** (2 * s) for k in range(1, n + 1))
    res = S % (D * 4 ** (s - 1))
    print("n = %d, s = %d, r = 0: S mod C(2n,n) 4^(s-1) = %d, printed 7.3 predicts C(2n-1,n) 4^(s-1)"
          " = %d" % (n, s, res, H * 4 ** (s - 1)) if n < 20 else
          "n = %d, s = %d, r = 0: S mod C(2n,n) 4^(s-1) is 0: %s" % (n, s, res == 0))
    assert res == 0
print("all second checks passed")
