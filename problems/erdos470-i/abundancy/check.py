"""Verify the paired-row bound and the two finite searches. Python 3.11+."""
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from math import prod
from pathlib import Path
import sys

D = Q(2009, 1000)
C = Q(2001, 1000)
A = Q(200675, 100000)
U = Q(1000001, 1000000)
LIMITS = {315: 675, 1155: 1100}
R = 70000
DIGEST = "6b3407af30791fb706ab4ceada01a649545a8666a2d34e19b7874463829430ff"


def finite(path):
    # The original grp06/erdos-470 module is an external, pinned dependency.
    assert sha256(path.read_bytes()).hexdigest() == DIGEST
    spec = spec_from_file_location("finite", path)
    f = module_from_spec(spec)
    spec.loader.exec_module(f)
    assert f.LIMIT == 78
    f.verify(False, C, 400, 16384, True)
    ordinary_group = f.group
    paired = Counter()

    def extended(parts, i, cap, target):
        for m, low in LIMITS.items():
            k = 3 if m == 315 else 4
            if len(parts) <= k or parts[k][1] < low:
                continue
            if prod(pp[-1] for pp in parts[:k]) != m:
                continue
            # The initial powers in the paired-row lemma are all exact.
            assert all(pp[-1]*pp[1] <= 2000 for pp in parts[:k])
            assert i > 0 and target == D
            paired[m] += 1
            return True
        return ordinary_group(parts, i, cap, target)

    from math import isqrt
    for r in range(f.PRIMES[-1]+2, 25000, 2):
        if all(r%d for d in range(3,isqrt(r)+1,2)):
            f.PRIMES.append(r)
            f.FACTORS.append(f.FACTORS[-1]*Q(r,r-1))
            f.SQUARES.append(f.SQUARES[-1]*Q(r*r,r*r-1))
    f.group = extended
    f.verify(False, D, 19000, 2000)
    print("paired groups", sorted(paired.items()))
    assert paired.keys() == LIMITS.keys()



def seeds():
    for m, low in LIMITS.items():
        K = 2*m - 6
        L = m - 6
        W = L - 6
        delta = 1 - Q(K, m)/D
        ds = [a for a in range(1, m+1) if m % a == 0]
        assert sum(ds) == K
        sums = {0}
        for a in ds[:-1]:
            sums |= {b+a for b in sums}
        assert all(a in sums for a in range(3, L-2))
        for values, step in ((sums, 2), (sums | {a+m for a in sums}, 6)):
            ordered = sorted(values)
            assert all(y-x <= step for x, y in zip(ordered, ordered[1:]))
        assert (W+1)*W >= 12*K and 5*W >= 2*K
        assert (delta - Q(2,K)-Q(13,5*low))*20000 > 74
        assert L*low > 2*R and L*low > 6*20000 and 2*K*low > 6*R and 6*R <= K*low
        assert D*m*(1-Q(75,R)-Q(75,low**2)) > K+7
        assert delta - Q(75,R) > Q(4,K)+Q(13,5*low)
        assert K*(1+(Q(2*low,K)+Q(8,5))*R) < low**3
        j = 0
        while True:
            width = W + 2*K*j
            p = max(low, width//2+1)
            if delta*p >= 75:
                break
            assert 2*j <= 72
            estimate = Q(1+2*j,p)
            estimate += sum(Q(1,min(R,p+i*(width+1))) for i in range(74-2*j))
            assert estimate < delta, (m, j, estimate, delta)
            j += 1
        print("paired-row inequalities", m, "cases", j)


def patterns(primes, ceiling, check):
    count = 0

    def visit(i, b, s, ds):
        nonlocal count
        if i == len(primes):
            count += 1
            if 1000*s <= 2001*b:
                check(b, s, ds)
            return
        p = primes[i]
        power = 1
        total = 0
        terms = []
        while power <= ceiling:
            terms += [power*d for d in ds if power*d <= ceiling]
            total += power
            visit(i+1, b*power, s*total, terms)
            power *= p

    visit(0, 1, 1, [1])
    return count


def short_cutoffs():
    from math import isqrt, lcm
    primes = [a for a in range(3, 177, 2)
              if all(a % b for b in range(2, isqrt(a)+1))]
    units = lcm(*range(1,177))

    def small(b, s, ds):
        score = 0
        for v in sorted(ds):
            score += units//v
            assert score + units//v <= 2*units

    def medium(b, s, ds):
        if b == 1:
            assert 1 + Q(len(primes),59) + U/47 < A
            return
        score = sum(units//d for d in ds if d < 47)
        for v in range(47,177,2):
            if b % v == 0:
                score += units//v
            # score/units + C*b/s - 1 + U/v < A
            assert (10**6*score + 1000001*(units//v))*s + 2001000*b*units < 3006750*s*units

    print("short cutoffs", patterns([p for p in primes if p<=46],46,small),
          patterns([p for p in primes if p<=58],176,medium))


def transfer():
    from math import comb, isqrt
    primes = [r for r in range(2,380) if all(r%t for t in range(2,isqrt(r)+1))]
    assert len(primes)==75 and primes[-1]==379
    assert C+U/176 < A and A*Q(399,400) > 2+U-1
    assert D*Q(2774,2775)**3 > A
    assert comb(75,2) > U*2774
    X = 576*2**11
    assert D*(1-Q(21,X)) > A
    for upper, t in ((2775,2),(X,4)):
        assert comb(75,t) >= upper and prod(primes) > upper**16
        assert prod(primes) > (10**6 * 2**75 * upper**t)**2
        assert 330*(4*75*76*(upper+1)**2 + (16*upper)**2)*3300 < 2**75
    Z = 46*400
    assert A*Q(378,379) > 2*U and A-U/Z>2
    assert Q(3*Z,2*Z-1)+U/2 < Q(201,100)
    assert Q(11*21,X-1)/(1-Q(2,X+1)) < Q(1,5000)
    bound = D/(1-Q(402,100*Z)-Q(1,5000))
    assert bound < Q(201,100)
    print("strict upper bound", bound)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled.")
    seeds()
    short_cutoffs()
    transfer()
    finite(Path(sys.argv[1]).resolve())
