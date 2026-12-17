#!/usr/bin/env python3
"""Exact checks for the counterexamples to Conjecture 5.2 of arXiv:2612.11603 (Chung).

Standard library only, Python 3.8 or later, exact integers only.

Notation. For n >= 2, p^e is the largest prime power with p^e <= n, b = n - p^e, and
B1(n) is the set of C(n, k) with b < k < n - b and gcd(n, k) = 1.  Conjecture 5.2 says
gcd B1(n) = n p for every odd n > 2 that is not a prime power.

Part 1 computes gcd B1(4782975) = 3 n p exactly, from Kummer's theorem only:
  * v_l C(n, k) is the number of borrows in the base l subtraction n - k;
  * for each prime l dividing n p, the minimum of v_l over the whole band is computed by a
    scan of all 2550874 indices k in the band prime to n;
  * for each prime l <= n not dividing n p, one member with v_l = 0 is exhibited
    (k = n - l^s, l^s the largest power of l not exceeding n);
  * primes l > n divide no C(n, k) with 0 < k < n.
Part 2 certifies further counterexamples by Lemma 3.1 of the source paper, with primality by
deterministic Miller-Rabin (valid below 3.3 * 10^24).
Part 3 checks the arithmetic facts used in the two families of the paper.
Part 4 checks s = 10 in the proof of Theorem 3, including a five-index gcd certificate.
"""
import sys
from math import comb, gcd, isqrt

if not __debug__:
    raise RuntimeError("Run these checks with Python assertions enabled")

def say(*a):
    print(*a, flush=True)


def borrows(a, c, q):
    """Number of borrows in the base q subtraction a - c (0 <= c <= a)."""
    br = 0
    cnt = 0
    while a or c:
        d = a % q - c % q - br
        if d < 0:
            br = 1
            cnt += 1
        else:
            br = 0
        a //= q
        c //= q
    return cnt


def trial_factor(m):
    f = {}
    d = 2
    while d * d <= m:
        while m % d == 0:
            f[d] = f.get(d, 0) + 1
            m //= d
        d += 1 if d == 2 else 2
    if m > 1:
        f[m] = f.get(m, 0) + 1
    return f


def mr(n):
    """Deterministic Miller-Rabin, correct for n < 3.3 * 10^24 (bases up to 41)."""
    if n < 2:
        return False
    small = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41)
    for p in small:
        if n % p == 0:
            return n == p
    assert n < 3317044064679887385961981
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in small:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def iroot(m, e):
    lo, hi = 1, 1 << (m.bit_length() // e + 1)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if mid ** e <= m:
            lo = mid
        else:
            hi = mid - 1
    return lo


def prime_of_power(m):
    """The prime r with m = r^e (e >= 1), or 0 if m is not a prime power."""
    if mr(m):
        return m
    for e in range(2, m.bit_length() + 1):
        r = iroot(m, e)
        if r < 2:
            break
        if r ** e == m and mr(r):
            return r
    return 0


# ---------------------------------------------------------------- Part 1
say("Part 1: n = 4782975 = 3^14 + 6")
n = 4782975
P = 4782971
assert n == 3 ** 14 + 6 and P == 3 ** 14 + 2 and n % 2 == 1
fn = trial_factor(n)
say("  n =", " * ".join(f"{q}^{e}" if e > 1 else str(q) for q, e in sorted(fn.items())))
assert fn == {3: 1, 5: 2, 63773: 1}
assert trial_factor(P) == {P: 1}
say("  4782971 is prime (trial division up to", isqrt(P), ")")
for m in range(P + 1, n + 1):
    f = trial_factor(m)
    assert len(f) >= 2
    say(f"  {m} = {f} has two prime factors, so it is not a prime power")
b = n - P
assert b == 4
say("  largest prime power <= n is p = 4782971, b(n) = 4, band 4 < k < 4782971")

targets = {3: None, 5: None, 63773: None, P: None}
minv = {q: 10 ** 9 for q in targets}
members = 0
for k in range(b + 1, n - b):
    if gcd(k, n) != 1:
        continue
    members += 1
    for q in targets:
        v = borrows(n, k, q)
        if v < minv[q]:
            minv[q] = v
            targets[q] = k
say(f"  indices k in the band prime to n: {members}")
for q in targets:
    say(f"  min over B1(n) of v_{q} C(n,k) = {minv[q]}, first attained at k = {targets[q]}")
assert members == 2550874
assert minv == {3: 2, 5: 2, 63773: 1, P: 1}

# primes l <= n not dividing n p: one member with v_l = 0
sieve = bytearray([1]) * (n + 1)
sieve[0] = sieve[1] = 0
for i in range(2, isqrt(n) + 1):
    if sieve[i]:
        sieve[i * i:: i] = bytearray(len(range(i * i, n + 1, i)))
checked = 0
for l in range(2, n + 1):
    if not sieve[l] or l in targets:
        continue
    ls = l
    while ls * l <= n:
        ls *= l
    k = n - ls
    assert b < k < n - b and gcd(k, n) == 1 and borrows(n, k, l) == 0, l
    checked += 1
say(f"  each of the {checked} other primes l <= n misses the member C(n, n - l^s)")
g = 3 ** 2 * 5 ** 2 * 63773 * P
assert g == 3 * n * P
say(f"  gcd B1(4782975) = 3^2 * 5^2 * 63773 * 4782971 = {g} = 3 n p, while n p = {n * P}")
say("  so Conjecture 5.2 fails at n = 4782975.")

# ---------------------------------------------------------------- Part 2
say("\nPart 2: further counterexamples, certified with Lemma 3.1 of the source")


def certify(n, q):
    """True if v_q(gcd B1(n)) > v_q(n p), by Lemma 3.1: no k in the band coprime to n has
    k - 1 digit-dominated by n - 1 in base q."""
    assert n % 2 == 1 and n % q == 0 and mr(q) and prime_of_power(n) == 0
    m = n
    while prime_of_power(m) == 0:
        m -= 1
    p = prime_of_power(m)
    bb = n - m
    assert p != q
    digits = []
    x = n - 1
    while x:
        digits.append(x % q)
        x //= q
    cands = [0]
    for i, d in enumerate(digits):
        cands = [c + j * q ** i for c in cands for j in range(d + 1)]
    inband = [c + 1 for c in cands if bb < c + 1 < n - bb]
    good = [k for k in inband if gcd(k, n) == 1]
    t = 0
    y = n
    while y % q == 0:
        y //= q
        t += 1
    say(f"  n = {n}: p^e = {m}, b = {bb}, q = {q}, v_q(n) = {t}; dominated indices {len(cands)},"
        f" in band {len(inband)}, coprime to n {len(good)}")
    return not good


larger = [(31381059645, 3), (282429536499, 3), (2541865828335, 3),
          (762939453135, 5), (762939453195, 5), (10460353935, 3)]
for N, q in larger:
    assert certify(N, q), N
say("  all six are counterexamples (q-adic valuation of the gcd exceeds that of n p)")

# ---------------------------------------------------------------- Part 3
say("\nPart 3: arithmetic facts behind the two families")
# Family A: n = 3^s + 6, s = 2 mod 4.
for s in range(2, 51, 4):
    N = 3 ** s + 6
    assert N % 5 == 0 and (3 ** s + 1) % 5 == 0 and N % 9 == 6
    pe = prime_of_power(3 ** s + 2)
    pp4 = prime_of_power(3 ** s + 4)
    ok = pe != 0 and pp4 == 0
    say(f"  s = {s:2d}: 3^s+2 prime power: {pe != 0}, 3^s+4 prime power: {pp4 != 0}"
        f" -> family A applies: {ok}")
    if ok:
        assert certify(N, 3)
# Family B: n = 3^s + 3^r + 3 with s = r + 15, r = 6 mod 84.
assert (3 ** 15 - 2) % 5 == 0 and (2 * 3 ** 15 - 1) % 43 == 0
assert pow(3, 4, 5) == 1 and pow(3, 2, 5) == 4 and pow(3, 42, 43) == 1 and pow(3, 6, 43) == 41
say("  5 | 3^15 - 2, 43 | 2*3^15 - 1, 3^2 = -1 mod 5, 3^6 = -2 mod 43, ord_5(3) = 4, 3^42 = 1 mod 43")
for r in range(6, 6 + 84 * 3, 84):
    s = r + 15
    N = 3 ** s + 3 ** r + 3
    assert (3 ** r + 1) % 5 == 0 and (3 ** r + 2) % 43 == 0 and N % 5 == 0 and N % 43 == 0
    assert (N - 1) % 8 == 6
    say(f"  r = {r}: 5 | 3^r + 1, 43 | 3^r + 2, 5 * 43 | n, n - 1 = 6 mod 8")
# Second family of the remark: s = r + 11, r = 34 mod 36, primes 5 and 19.
assert (3 ** 11 - 2) % 5 == 0 and (2 * 3 ** 11 - 1) % 19 == 0
for r in (34, 70):
    s = r + 11
    N = 3 ** s + 3 ** r + 3
    assert (3 ** r + 1) % 5 == 0 and (3 ** r + 2) % 19 == 0 and N % 5 == 0 and N % 19 == 0
say("  remark: 5 | 3^11 - 2, 19 | 2*3^11 - 1; for r = 34, 70 the primes 5, 19 divide 3^r+1, 3^r+2 and n")
assert certify(3 ** 45 + 3 ** 34 + 3, 3)
say("\nPart 4: the example s = 10 in the proof of Theorem 3 (3^10 + 2 and 3^10 + 4 both prime)")
def v3(x):
    c = 0
    while x % 3 == 0:
        x //= 3
        c += 1
    return c
def small_prime(x):
    return x > 1 and all(x % d for d in range(2, isqrt(x) + 1))
n10 = 3 ** 10 + 6
assert small_prime(n10 - 4) and small_prime(n10 - 2) and not small_prime(n10 - 1) and not small_prime(n10)
assert (n10 - 1) % 4 == 2 and n10 % 3 == 0 and n10 % 5 == 0  # n - 1 = 2 mod 4 is no prime power above 2; n is composite
say(f"  n = {n10}: {n10 - 4} and {n10 - 2} are prime, so p^e = {n10 - 2} and b(n) = 2")
assert v3(comb(n10, 4)) == 1 and v3(n10 * (n10 - 2)) == 1
indices = (4, 7, 19, 37, 29527)
g10 = 0
for k in indices:
    assert 2 < k < n10 - 2 and gcd(n10, k) == 1
    g10 = gcd(g10, comb(n10, k))
assert g10 == n10 * (n10 - 2)
say("  k = 4 is admissible and v_3 C(n, 4) = 1, so the hypothesis on 3^s + 4 is needed for divisibility by 9.")
# Corollary 3.6 gives np as a common divisor. The subset gives a matching upper bound.
say(f"  The gcd at k in {indices} is {g10} = n p. With Corollary 3.6 this proves gcd B1(n) = n p.")

say("\nAll checks passed")
