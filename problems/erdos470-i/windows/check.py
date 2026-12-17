"""Exact tests of the prime rectangles for an even almost-perfect base."""
from fractions import Fraction as Q
from math import isqrt


def trial_prime(n):
    if n % 2 == 0 or n < 3:
        return n == 2
    return all(n % d for d in range(3, isqrt(n)+1, 2))


def integers_inside(l, r):
    return range(l.numerator // l.denominator+1, -(-r.numerator // r.denominator))


def main():
    m = 2**36
    s = 2*m-1
    A = 2**21
    w = Q(s, 1000*A)

    def f(z):
        return Q(s*(z+1), s-z)

    def F(z):
        return z*f(z)

    # Enclose the real root z between integral l and r, then take
    # subintervals guaranteed to lie in the two open intervals.
    nr = npair = hit = 0
    used_p, used_q = set(), set()
    for j in range(5*A*A//s+10):
        target = Q((4*j+1)*s, 2)
        l, r = 5*A//4, 3*A//2
        if not F(l) <= target <= F(r):
            continue
        while r-l > 1:
            mid = (l+r)//2
            if F(mid) <= target:
                l = mid
            else:
                r = mid
        assert F(l) <= target <= F(r)
        aa = [a for a in integers_inside(Q(r), l+w) if trial_prime(2*s-a)]
        bb = [b for b in integers_inside(f(r)-2*w, f(l)-w) if trial_prime(2*s+b)]
        nr += 1
        assert not used_p.intersection(aa) and not used_q.intersection(bb)
        used_p.update(aa)
        used_q.update(bb)
        hit += bool(aa and bb)
        for a in aa:
            for b in bb:
                p, q = 2*s-a, 2*s+b
                n = m*p*q
                E = s*(p+1)*(q+1)-2*n
                assert s < p < q and 0 < E < p*q
                assert E == s*(1+a-b)+a*b
                assert 4*abs(a*b-target) < s
                assert 4*max(a,b)*E < s*p
                # No coefficients even when all integers in [0,s] are allowed.
                for i in range(E//p+1):
                    assert (E-i*p) % q > s
                # Direct deficiency tests after deleting one prime.
                assert (m-1)*(p+1)*(q+1) < n
                assert s*(q+1) < 2*m*q and s*(p+1) < 2*m*p
                if not npair:
                    print(f"first p={p}, q={q}, a={a}, b={b}, E={E}, j={j}")
                npair += 1
    assert npair > 0
    print(f"m={m}, S={s}, A={A}, rectangles={nr}, hits={hit}, pairs={npair}")


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    main()
