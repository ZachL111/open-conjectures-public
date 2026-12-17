#!/usr/bin/env python3
"""Second, separately written check of the counterexamples to Conjecture 5.2 of arXiv:2612.11603.

Standard library only, Python 3.8 or later, exact integers only.  The methods differ from verify.py:
  * primes come from a sieve of Eratosthenes or from trial division, never from Miller-Rabin;
  * p-adic valuations of binomial coefficients come from Legendre's formula
    v_l C(n, k) = sum_i (floor(n / l^i) - floor(k / l^i) - floor((n - k) / l^i)),
    not from Kummer's borrow count;
  * for small n, gcd B1(n) is computed directly from the binomial coefficients themselves.
"""
from math import gcd, isqrt

if not __debug__:
    raise RuntimeError("Run these checks with Python assertions enabled")

def say(*a):
    print(*a, flush=True)


def legendre(n, k, l):
    v = 0
    lk = l
    while lk <= n:
        v += n // lk - k // lk - (n - k) // lk
        lk *= l
    return v


def is_prime_td(m):
    if m < 2:
        return False
    if m % 2 == 0:
        return m == 2
    r = isqrt(m)
    d = 3
    while d <= r:
        if m % d == 0:
            return False
        d += 2
    return True


def prime_of_power_td(m):
    """Prime r with m = r^e, else 0, by trial division."""
    if m < 2:
        return 0
    d = 2
    while d * d <= m:
        if m % d == 0:
            while m % d == 0:
                m //= d
            return d if m == 1 else 0
        d += 1
    return m


def largest_prime_power(n):
    m = n
    while prime_of_power_td(m) == 0:
        m -= 1
    return m, prime_of_power_td(m)


# ------------------------------------------------------------------ A. definitions against the source
say("A. gcd B1(n) from the binomial coefficients themselves")


def gcd_B1(n):
    pe, p = largest_prime_power(n)
    b = n - pe
    g = 0
    c = 1
    for k in range(1, n - b):
        c = c * (n - k + 1) // k
        if k > b and gcd(n, k) == 1:
            g = gcd(g, c)
    return g, p, b


table = {34: 2 ** 3 * 17, 246: 2 * 3 ** 2 * 41, 630: 2 * 3 ** 2 * 5 ** 2 * 7, 2196: 2 ** 2 * 3 ** 3 * 61}
for n, val in table.items():
    g, p, b = gcd_B1(n)
    assert g == val, (n, g)
    say(f"  n = {n}: gcd B1(n) = {g}, as in the table of Section 4 of the source")
count = 0
for n in range(3, 2402, 2):
    if prime_of_power_td(n):
        continue
    g, p, b = gcd_B1(n)
    assert g == n * p, n
    count += 1
assert count == 819
say(f"  odd n <= 2401, not prime powers: gcd B1(n) = n p for all {count} of them")

# ------------------------------------------------------------------ B. n = 4782975 by Legendre's formula
say("\nB. n = 4782975 by Legendre's formula")
n = 4782975
sieve = bytearray([1]) * (n + 1)
sieve[0] = sieve[1] = 0
for i in range(2, isqrt(n) + 1):
    if sieve[i]:
        sieve[i * i:: i] = bytearray(len(range(i * i, n + 1, i)))
pp = [m for m in range(n - 10, n + 1) if prime_of_power_td(m)]
assert sieve[4782971] and pp[-1] == 4782971
say(f"  sieve: 4782971 is prime; prime powers in [n - 10, n]: {pp}")
p = 4782971
b = n - p
lo = {3: None, 5: None, 63773: None, p: None}
members = 0
for k in range(b + 1, n - b):
    if k % 3 == 0 or k % 5 == 0 or k % 63773 == 0:
        continue
    members += 1
    for l in lo:
        v = legendre(n, k, l)
        if lo[l] is None or v < lo[l]:
            lo[l] = v
say(f"  {members} indices k in the band prime to n; minimum valuations over B1(n): {lo}")
assert members == 2550874
assert lo == {3: 2, 5: 2, 63773: 1, p: 1}
say("  every member is divisible by 9 = 3 * 3^(v_3(n p))")

# ------------------------------------------------------------------ C. larger counterexamples
say("\nC. larger counterexamples: Lucas candidates and Legendre's formula, trial-division primes")


def lucas_nonzero(m, q):
    """All j with C(m, j) not divisible by q, from Lucas's recursion C(m, j) = C(m mod q, j mod q) *
    C(m div q, j div q) mod q."""
    if m == 0:
        return [0]
    rest = lucas_nonzero(m // q, q)
    return [j0 + q * j1 for j1 in rest for j0 in range(m % q + 1)]


for N, q in [(31381059645, 3), (282429536499, 3), (2541865828335, 3),
             (762939453135, 5), (762939453195, 5), (10460353935, 3)]:
    assert N % 2 == 1 and N % q == 0 and is_prime_td(q) and prime_of_power_td(N) == 0
    pe, p = largest_prime_power(N)
    assert p != q and is_prime_td(p)
    b = N - pe
    t = 0
    y = N
    while y % q == 0:
        y //= q
        t += 1
    # by Lemma 3.1 a member has v_q = t exactly when k - 1 is a Lucas candidate for N - 1
    for j in lucas_nonzero(N - 1, q):
        k = j + 1
        if b < k < N - b and gcd(k, N) == 1:
            raise SystemExit(f"not a counterexample: {N}")
    # spot check: members just above b and just below p^e have v_q > t
    seen = 0
    for k in list(range(b + 1, b + 2000)) + list(range(pe - 2000, pe)):
        if gcd(k, N) == 1:
            assert legendre(N, k, q) > t
            seen += 1
    say(f"  n = {N}: p^e = {pe} (p = {p}, prime by trial division), b = {b}, v_{q}(n) = {t};"
        f" no Lucas candidate is a member; {seen} members near the ends have v_{q} > {t}")
say("\nAll checks passed")
