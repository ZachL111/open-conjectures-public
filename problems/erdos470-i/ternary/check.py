"""Integer checks for the three-prime paper. No assertion of an odd example."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import isqrt, gcd, prod
from bisect import bisect_left


def divisors(m):
    return [u for u in range(1, m + 1) if m % u == 0]


def sums(digits):
    a = {0}
    for d in digits:
        a |= {s + d for s in a}
    return sorted(a)


def actual_gap(digits):
    a = sums(digits)
    return max(b - t for t, b in zip(a, a[1:]))


def digit_gap(digits):
    return max(t - sum(b for b in digits if b < t) for t in digits)


def pair_sum(z):
    return sum(a * b for a, b in combinations(z, 2))


def slack(d, v, h):
    w = [F(1, x) for x in v]
    return 1 - sum(y * a for y, a in zip(h, w)) - d * pair_sum(w) / sum(w)


def check_gaps():
    num = 0
    for k in range(1, 8):
        for a in combinations_with_replacement(range(1, 10), k):
            assert actual_gap(a) == digit_gap(a)
            num += 1
    print("Subset sums versus the digit formula, lists checked", num)


def check_pools():
    num, active, strict = 0, 0, 0
    models = [(m, divisors(m)) for m in range(2, 45)]
    real = len(models)
    models.extend((m, [1, m-3, m]) for m in (17, 23, 31, 41))
    for m, a in models:
        G, S = actual_gap(a), sum(a)
        d = 2 * m - S
        if d <= 0:
            continue
        for k in (3, 4):
            for z in combinations_with_replacement(range(1, 10), k):
                # A denominator of two allows small rational coefficients.
                if sum(z) < 2 * d or any(G*y > S*x for x, y in zip(z, z[1:])):
                    continue
                num += 1
                digits = [x * u for x in a for u in z]
                gap = actual_gap(digits)
                if d >= 2 and 2 * G <= (k-1) * (2+d):
                    active += 1
                    assert 2 * gap <= pair_sum(z)
                if 2 * gap <= pair_sum(z):
                    continue
                strict += 1
                t = max(digits, key=lambda b: b - sum(c for c in digits if c < b))
                assert t <= m * min(z)
                v = [min(u for u in a if x*u >= t) for x in z]
                h = [sum(u for u in a if u < b) for b in v]
                assert slack(d, v, h) > 0
                for idx in combinations(range(k), 3):
                    assert slack(d, [v[i] for i in idx], [h[i] for i in idx]) > 0
    assert num and active and strict
    print("Weighted pools checked from", real, "divisor lists and 4 synthetic lists")
    print("Total", num, "inside the barrier", active,
          "with a gap above the pair cost", strict)


def check_corners():
    num = 0
    for k in range(3, 22):
        for d in range(2, 51):
            g = (k-1) * (1+F(d, 2))
            b = 1 / (1+g)
            for j in range(k+1):
                # Zeros already cost one. Test all other corners by symmetry.
                h = (k-j) * b
                r = F(j*(j-1), 2) + j*(k-j)*b + F((k-j)*(k-j-1), 2)*b*b
                assert h + d*r / (j+h) >= 1
                num += 1
    print("Nonzero corner types checked", num)


def primes(a, b):
    return [p for p in range(max(a, 2), b+1)
            if all(p % t for t in range(2, isqrt(p)+1))]


def check_arithmetic():
    count, positive, certified = 0, 0, 0
    for m in range(2, 57):
        a = divisors(m)
        S = sum(a)
        if S >= 2*m:
            continue
        d = 2*m-S
        for p in combinations([q for q in primes(3, 31) if m % q], 3):
            T = prod(p)
            E = S * prod(t+1 for t in p) - 2*m*T
            L = S * (1+sum(p))
            assert E == L + S*sum(T//t for t in p) - d*T
            count += 1
            if not 0 < E < T:
                continue
            positive += 1
            v = [E*t//T+1 for t in p]
            h = [sum(u for u in a if u < b) for b in v]
            layers = [1, *p, *(T//t for t in p), T]
            all_d = [u*w for u in a for w in layers]
            # Check the bound even if the proposed upper cutoffs exceed m.
            assert sum(b for b in all_d if b <= E) <= L+sum(y*(T//t) for y, t in zip(h, p))
            if max(v) <= m and L+sum(y*(T//t) for y, t in zip(h, p)) < E:
                assert sum(b for b in all_d if b <= E) < E
                assert all(sum(b for b in all_d if b % q == 0) < 2*m*T
                           for q in primes(2, max(m, max(p))) if (m*T) % q == 0)
                certified += 1
    print("Arithmetic expansions checked", count, "with 0 < E < T", positive,
          "passing the full sufficient test", certified)


def check_models():
    # The list [1,m-3,m] has sum 2m-2 but is NOT the divisor list of m.
    # Exact examples of the analytic inequalities are tested on this list.
    m, d = 100003, 2
    assert primes(m, m) == [m]
    a = [1, m-3, m]
    S = sum(a)
    assert S == 2*m-d and S != m+1
    for v in ((8, 8, 8), (1, 8, 8), (7, 8, 9)):
        h = [sum(b for b in a if b < t) for t in v]
        rho = slack(d, v, h)
        H = sum(F(b,t) for b,t in zip(h, v))
        A = sum(F(1,t) for t in v)
        X = (S*A-H-rho/2)/d
        assert rho > 0 and X*rho >= 1000
        delta = rho/100
        bands = [primes(-(-X*t*(1-delta)//1), X*t*(1+delta)//1) for t in v]
        # Solve for the real centre of the last reciprocal. For each p,q
        # test the closest prime from each side, stopping at one witness.
        hit = None
        for p, q in product(*bands[:2]):
            if p == q:
                continue
            target = A/X - F(1,p) - F(1,q)
            if target <= 0:
                continue
            i = bisect_left(bands[2], 1/target)
            for r in bands[2][max(0, i-1):i+1]:
                if r in (p, q) or gcd(m, p*q*r) != 1:
                    continue
                if abs(F(1,r)-target)*X*S*1000 >= rho:
                    continue
                t = (p,q,r)
                T = prod(t)
                E = S*prod(u+1 for u in t)-2*m*T
                L = S*(1+sum(t))
                assert L+sum(y*(T//u) for y,u in zip(h,t)) < E < T
                assert all(E < b*(T//u) for b,u in zip(v,t))
                layers = [1,*t,*(T//u for u in t),T]
                assert E not in sums([w*b for w in layers for b in a if w*b <= E])
                # With the true divisor sum the same integer is deficient.
                assert (m+1)*prod(u+1 for u in t) < 2*m*T
                hit = t
                break
            if hit:
                break
        assert hit
        print("Synthetic digit list only, cutoffs", v, "primes", hit,
              "actual product deficient")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    check_gaps()
    check_pools()
    check_corners()
    check_arithmetic()
    check_models()
