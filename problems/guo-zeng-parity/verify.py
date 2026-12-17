"""Exact checks for the parity of the Guo-Zeng sums (Conjecture 6.2 of arXiv:1008.3316).

Standard library only, Python 3.9 or later. Every decision uses exact integers.
Run: python3 -I verify.py > actual.txt && diff -u verification.txt actual.txt
"""
from math import comb, factorial

if not __debug__:
    raise RuntimeError("run without -O: the checks use assert")


R_CHAIN = (0, 1, 2, 5)
R_PAR = (0, 1, 3, 7)


def numerator(n, p, r, alt):
    """sum_{k=0}^n e^k (2k+1)^(2r+1) C(2n+1, n-k)^p."""
    return sum(
        ((-1) ** k if alt else 1) * (2 * k + 1) ** (2 * r + 1) * comb(2 * n + 1, n - k) ** p
        for k in range(n + 1))


def ecoef(r, umax, alt):
    """e_r(u) for u <= umax: e_0 = 1 (positive) or [u = 0] (alternating),
    e_{r+1}(u) = (2u+1)^2 e_r(u) - 4u^2 e_r(u-1)."""
    e = [1 if (not alt or u == 0) else 0 for u in range(umax + 1)]
    for _ in range(r):
        e = [(2 * u + 1) ** 2 * e[u] - (4 * u * u * e[u - 1] if u else 0) for u in range(umax + 1)]
    return e


def hsum(r, u, alt):
    return sum(((-1) ** k if alt else 1) * (2 * k + 1) ** (2 * r + 1) * comb(2 * u + 1, u - k)
               for k in range(u + 1))


def chain(n, r, t, alt):
    """G_0(z) = sum_u C(z,u) C(n,u) e_r(u); G_{s+1}(z) = sum_u C(z,u) C(2n+1,n-u) G_s(u)."""
    e = ecoef(r, n, alt)
    G = [sum(comb(z, u) * comb(n, u) * e[u] for u in range(z + 1)) for z in range(n + 1)]
    for _ in range(t):
        G = [sum(comb(z, u) * comb(2 * n + 1, n - u) * G[u] for u in range(z + 1))
             for z in range(n + 1)]
    return G


def bits(x):
    return {i for i in range(x.bit_length()) if x >> i & 1}


def pos_rule(n):
    return n & (n + 1) == 0          # n = 2^b - 1


def alt_rule(n):
    return n % 2 == 0 and n & (n >> 1) == 0   # even, no two adjacent ones


def printed_alt_rule(n):
    return any(n == 2 ** b + 2 ** c for b in range(8) for c in range(8))


def main():
    # 1. Inner sums: u!^2 h_r(u) = (2u+1)! e_r(u).
    count = 0
    for alt in (False, True):
        for r in range(7):
            e = ecoef(r, 25, alt)
            for u in range(26):
                assert factorial(u) ** 2 * hsum(r, u, alt) == factorial(2 * u + 1) * e[u]
                if u:
                    assert e[u] % 2 == (0 if alt else 1)
                count += 1
    print("inner sum identity u!^2 h = (2u+1)! e:", count, "cases")

    # 2. Chain identity N = (2n+1) C(2n,n) G_{p-2}(n).
    count = 0
    for alt in (False, True):
        for n in range(0, 25):
            for p in (3, 5, 7, 9):
                for r in R_CHAIN:
                    G = chain(n, r, p - 2, alt)[n]
                    assert numerator(n, p, r, alt) == (2 * n + 1) * comb(2 * n, n) * G
                    count += 1
    print("chain identity N = (2n+1) C(2n,n) G:", count, "cases, r in", list(R_CHAIN))

    # 3. Closed forms of the chain sums modulo two on every z whose bits lie in those of n.
    count = 0
    for alt in (False, True):
        for n in range(0, 40):
            S, B = bits(n), bits(2 * n + 1)
            c0 = 1 if alt else 0
            for t in range(0, 6):
                G = chain(n, 1, t, alt)
                for z in range(n + 1):
                    Z = bits(z)
                    if not Z <= S:
                        continue
                    if (S - Z) <= B:
                        want = ((c0 + t) ** len(Z & B) * c0 ** len(Z - B)) % 2
                        assert G[z] % 2 == want, (alt, n, t, z)
                        count += 1
    print("closed forms of G_t(z) mod 2:", count, "cases")

    # 4. The two parity statements directly from the quotients.
    count = 0
    for n in range(0, 97):
        C = comb(2 * n, n)
        for p in (3, 5, 7, 9, 11):
            for r in R_PAR:
                for alt in (False, True):
                    N = numerator(n, p, r, alt)
                    q, rem = divmod(N, (2 * n + 1) * C)
                    assert rem == 0
                    Q = N // C
                    assert Q % 2 == (alt_rule(n) if alt else pos_rule(n))
                    count += 1
    print("parity of the quotients for n <= 96:", count, "cases, r in", list(R_PAR))

    # 5. The printed alternating criterion.
    for n in (3, 6, 42):
        Q = numerator(n, 3, 0, True) // comb(2 * n, n)
        print("n =", n, "a = 1, r = 0: quotient", Q, "parity", Q % 2,
              "printed rule", int(printed_alt_rule(n)))
    bad = [n for n in range(1, 65) if alt_rule(n) != printed_alt_rule(n)]
    print("n <= 64 where the printed alternating rule is wrong (b, c >= 0):", bad)
    bad1 = [n for n in range(1, 65)
            if alt_rule(n) != any(n == 2 ** b + 2 ** c for b in range(1, 8) for c in range(1, 8))]
    print("n <= 64 where it is wrong with b, c >= 1:", bad1)
    print("all checks passed")


if __name__ == "__main__":
    main()
