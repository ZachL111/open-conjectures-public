"""Independent second check for the Guo-Zeng parity results.

Standard library only (no math.comb), Python 3.9 or later, exact integers only.
Methods differ from verify.py: binomials from Pascal rows, parity from 2-adic valuations
and Kummer's count, criteria from binary strings, and odd chains enumerated one by one.
Run: python3 -I second.py > second-actual.txt && diff -u second.txt second-actual.txt
"""

if not __debug__:
    raise RuntimeError("run without -O: the checks use assert")

ROWS = [[1]]


def row(m):
    while len(ROWS) <= m:
        last = ROWS[-1]
        ROWS.append([1] + [last[i] + last[i + 1] for i in range(len(last) - 1)] + [1])
    return ROWS[m]


def C(m, j):
    return row(m)[j] if 0 <= j <= m else 0


def v2(x):
    assert x != 0
    v = 0
    while x % 2 == 0:
        x //= 2
        v += 1
    return v


def total(n, p, r, sign):
    s = 0
    for j in range(n + 1):          # j = n - k
        k = n - j
        s += sign ** k * (2 * k + 1) ** (2 * r + 1) * C(2 * n + 1, j) ** p
    return s


def mersenne(n):
    return set(bin(n + 1)[2:].lstrip("1")) <= {"0"} and bin(n + 1)[2:].count("1") == 1


def sparse_even(n):
    s = bin(n)[2:]
    return s.endswith("0") and "11" not in s


def chains(n, steps, last_ok):
    """Weighted chain sum: z_0 = n >= z_1 >= ... >= z_steps, weight
    prod C(z_{i-1}, z_i) C(2n+1, n - z_i), times last_ok(z_steps). Also the number of odd terms."""
    total_weight = 0
    odd_terms = 0
    stack = [(n, 0, 1)]
    while stack:
        z, depth, w = stack.pop()
        if depth == steps:
            total_weight += w * last_ok(z)
            if (w * last_ok(z)) % 2:
                odd_terms += 1
            continue
        for u in range(z + 1):
            stack.append((u, depth + 1, w * C(z, u) * C(2 * n + 1, n - u)))
    return total_weight, odd_terms


def main():
    # Parity through valuations: Q odd iff v2(N) = number of ones of n (Kummer).
    cases = 0
    for n in range(1, 129):
        center = C(2 * n, n)
        assert v2(center) == bin(n).count("1")
        for p in (3, 5, 7):
            for r in (0, 2, 4):
                for sign in (1, -1):
                    N = total(n, p, r, sign)
                    assert N % ((2 * n + 1) * center) == 0
                    # N = 0 happens (n = 1, p = 5, r = 2, sign -1); the quotient 0 is even.
                    odd = N != 0 and v2(N) == bin(n).count("1")
                    assert odd == (mersenne(n) if sign == 1 else sparse_even(n)), (n, p, r, sign)
                    cases += 1
    print("valuation parity checks:", cases)

    # Explicit chains for r = 0, where the end weight is C(n+z, z) (positive) or 1 (alternating).
    cases = 0
    for n in range(0, 14):
        ones = bin(n).count("1")
        shared = bin(n & (2 * n + 1)).count("1")
        for p in (3, 5):
            for sign in (1, -1):
                if sign == 1:
                    end = lambda z, n=n: C(n + z, z)
                else:
                    end = lambda z: 1
                weight, odd_terms = chains(n, p - 2, end)
                N = total(n, p, 0, sign)
                assert N == (2 * n + 1) * C(2 * n, n) * weight
                if sign == 1:
                    expect = (p - 2) ** ones if (n & (2 * n + 1)) == n else 0
                else:
                    expect = (p - 1) ** shared
                assert odd_terms == expect, (n, p, sign, odd_terms, expect)
                cases += 1
    print("explicit chain sums and odd-chain counts:", cases)

    value = total(6, 3, 0, -1)
    assert value % 924 == 0
    print("n = 6, a = 1, r = 0, alternating quotient:", value // 924)
    # Closed forms at a = 1, r = 0 (Remark in the paper): N_{-1}(n) = (3n+1)!/n!^3 up to sign, so the quotient
    # is (2n+1) C(3n+1, n); N_1(n) = (2n+1) C(2n, n) sum_k C(n+k, k)^2, and the last factor has the parity of C(2n+1, n).
    from math import factorial, comb
    closed = 0
    for n in range(1, 301):
        alt = total(n, 3, 0, -1)
        assert abs(alt) == factorial(3 * n + 1) // factorial(n) ** 3
        assert abs(alt) // comb(2 * n, n) == (2 * n + 1) * comb(3 * n + 1, n)
        pos = total(n, 3, 0, 1)
        last = sum(comb(n + k, k) ** 2 for k in range(n + 1))
        assert pos == (2 * n + 1) * comb(2 * n, n) * last and last % 2 == comb(2 * n + 1, n) % 2
        closed += 1
    print("closed forms at a = 1, r = 0 checked for n <= 300:", closed, "values of n")
    print("second check passed")


if __name__ == "__main__":
    main()
