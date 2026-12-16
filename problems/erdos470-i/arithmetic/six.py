"""Arithmetic and subset-sum certificate for odd weird numbers through support 6.

Use python3 -IB six.py. Read the proof in README.md before interpreting the log.
"""
from bisect import bisect_left, bisect_right
from collections import Counter
from functools import lru_cache
from math import gcd, isqrt

if not __debug__:
    raise RuntimeError("Enable assertions")

# For a large last base, include every odd candidate. This can only
# increase the set of branches tested.
BOUND = 5_000_000
sieve = bytearray([1]) * (BOUND + 1)
for a in range(2, isqrt(BOUND) + 1):
    if sieve[a]:
        sieve[a*a::a] = bytes((BOUND - a*a)//a + 1)
small = [p for p in range(3, BOUND+1, 2) if sieve[p]]
del sieve


def bases(lo, hi):
    if lo > hi:
        return ()
    if hi <= BOUND:
        return small[bisect_left(small, lo):bisect_right(small, hi)]
    assert hi - lo <= 10_000
    return range(lo | 1, hi + 1, 2)


def divisors(P):
    ds = [1]
    for p, z, _ in P:
        old = ds[:]
        power = 1
        while power < z:
            power *= p
            ds.extend(power * d for d in old)
        assert power == z
    ds.sort()
    return ds


def gap(ds):
    G = T = 0
    for x in ds[:-1]:
        G = max(G, x-T)
        T += x
    return G, T


def interval(ds):
    """Return B, G and a bit mask of possible missing sums below B."""
    G = T = 0
    bits = 1
    for i, x in enumerate(ds[:-1]):
        if T + x > 250_000:
            return None
        G = max(G, x-T)
        T += x
        bits |= bits << x
        if i < 6 or not (bits >> (T//2)) & 1:
            continue
        B = ((~bits) & ((1 << (T//2))-1)).bit_length()
        if B >= 10_000:
            continue
        S = T
        for d in ds[i+1:-1]:
            if d > S-2*B+1:
                break
            S += d
        else:
            return B, G, (~bits) & ((1 << B)-1)
    return None


def dmin(k, m):
    """Certified by the first three runs in main(), for deficient multiples of m."""
    if k == 3:
        return 6 if 315 % m == 0 else 18
    if k == 4:
        return 6 if 1155 % m == 0 else 18
    assert k == 5
    return 30


def certificate(P, m, s, r):
    if len(P) < 3 or 4*s < 7*m:
        return None
    result = interval(divisors(P))
    if result is None:
        return None
    B, G, missing = result
    t = s - m - 2*B + 1
    if 2*t < m:
        return None
    for j in range(r):
        if t*dmin(len(P)+j, m) < 2*(r-j)*G*m:
            return None
    for i, (p, z, active) in enumerate(P):
        if not active:
            continue
        A = m//z
        GA, LA = gap(divisors(P[:i]+P[i+1:]))
        if p*z*GA > t or 2*p*LA < A:
            return None
        if (5 if p == 3 else 3)*LA < A:
            return None
    return missing


# Trial divisors here are an optional filter. Missing a factor costs time only.
ODD = sum(1 << e for e in range(1, 10_000, 2))
trial = bases(3, 1200)


@lru_cache(10_000)
def odd_possible(p, z, e):
    j = (p*z-1)//(p-1)
    return all(j % l or pow(-2*e, (l-1)//2, l) != l-1 for l in trial)


def restrict(P, fixed, m, holes):
    """Necessary conditions on an actual excess e in the current box."""
    y = gcd(m, fixed)
    if y >= holes.bit_length():
        return 0
    if fixed % 2 == 0:
        holes &= ~ODD
    result = 0
    while holes:
        b = holes & -holes
        e = b.bit_length()-1
        holes -= b
        if e % y:
            continue
        if e % 2:
            if any(not f and not odd_possible(p,z,e) for p,z,f in P):
                continue
        elif fixed % 4 == 0 and e % 4 != 2:
            continue
        result |= b
    return result


def representation(P, target):
    """Exact union of intervals, dropping sums above the target."""
    runs = [(0, 0)]
    for x in divisors(P)[:-1]:
        if x > target:
            break
        both = runs + [(a+x, b+x) for a,b in runs if a+x <= target]
        runs = []
        for a,b in sorted(both):
            if b >= target:
                return True
            if runs and a <= runs[-1][1]+1:
                runs[-1] = runs[-1][0], max(runs[-1][1], b)
            else:
                runs.append((a,b))
    return False


def direct(P, e, stats):
    assert e > 0
    stats["direct"] += 1
    assert representation(P, e), (P, e)


def endings(P, s, d, pl, holes, stats):
    """Test all q with m q abundant. Larger powers then have an abundant divisor."""
    upper = (s-1)//d
    if upper < pl:
        return
    if holes is None:
        stats["raw ranges"] += 1
        for q in bases(pl, upper):
            direct(P+((q,q,True),), s-d*q, stats)
        return
    stats["covered ranges"] += 1
    stats["largest endpoint"] = max(stats["largest endpoint"], upper)
    # The terminal new prime has exponent one. The excess is even.
    holes &= ~ODD
    while holes:
        b = holes & -holes
        holes -= b
        e = b.bit_length()-1
        q, rem = divmod(s-e, d)
        if not rem and q >= pl and q in bases(q, q):
            direct(P+((q,q,True),), e, stats)


def verify(k, limit=0):
    """A positive limit requests the strictly deficient auxiliary sieve."""
    stats = Counter()
    tiny = set()

    def search(P, r, holes=None):
        stats["boxes"] += 1
        m = s = h = g = fixed = 1
        ray = None
        for i,(p,z,active) in enumerate(P):
            j = (p*z-1)//(p-1)
            m *= z
            s *= j
            if active:
                h *= p
                g *= p-1
                if not ray or p*z < ray[0]:
                    ray = p*z, i
            else:
                h *= j
                g *= z
                fixed *= j
        d = 2*m-s
        D = 2*g-h
        if d <= 0:
            if not limit and not r and d < 0:
                if holes is None or (-d < holes.bit_length() and (holes >> (-d)) & 1):
                    direct(P, -d, stats)
            return
        if r:
            pl = P[-1][0]+2 if P else 3
            if (2*m*pl-limit)*g*(pl-1)**r > h*m*pl**(r+1):
                return
        else:
            if D*m > limit*g or (not limit and D >= 0):
                return
            if limit and d <= limit:
                tiny.add((m,d))
            if not ray:
                return

        if not limit:
            if holes is None:
                holes = certificate(P,m,s,r)
                if holes is not None:
                    stats["certificates"] += 1
            if holes is not None:
                holes = restrict(P,fixed,m,holes)
                if not holes:
                    stats["empty masks"] += 1
                    return
                if not holes & ~ODD:
                    # Odd sigma requires all exponents even.
                    for i,(p,z,active) in enumerate(P):
                        if active and isqrt(z)**2 != z:
                            search(P[:i]+((p,z*p,True),)+P[i+1:],r,holes)
                            return

        # This heuristic only decides whether to split an exponent ray
        # before or after selecting the next base.
        if ray and (not r or D <= 0 or
                    (d*g-m*D)*3 > (m*D if r >= 2 else m*D*D//g)):
            _,i = ray
            p,z,_ = P[i]
            search(P[:i]+((p,z,False),)+P[i+1:],r,holes)
            search(P[:i]+((p,p*z,True),)+P[i+1:],r,holes)
            return
        assert r and D > 0
        if not limit and r == 1:
            endings(P,s,d,pl,holes,stats)
        upper = (2*g*r+limit*g//m)//D
        for q in bases(max(pl,s//d+1),upper):
            if (2*m*q-limit)*g*(q-1)**r > h*m*q**(r+1):
                break
            search(P+((q,q,True),),r-1,holes)

    search((),k)
    print("deficient" if limit else "weird", k, dict(sorted(stats.items())), sorted(tiny), flush=True)
    return tiny


if __name__ == "__main__":
    assert verify(3,17) == {(315,6)}
    assert verify(4,17) == {(1155,6)}
    assert verify(5,29) == set()
    for k in range(1,7):
        verify(k)
