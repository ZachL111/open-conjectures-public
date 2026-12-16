"""Small exact tests for the lemmas of main.tex. No asymptotic inference."""
from bisect import bisect_right
from fractions import Fraction
from itertools import combinations, product
from math import comb, isqrt, prod

if not __debug__:
    raise RuntimeError("Assertions are required")


def subsets(values):
    for j in range(len(values)+1):
        yield from combinations(values, j)


def weights(factors):
    return sorted({prod(s) for s in subsets(factors)})


def sigma_reciprocals(primes):
    m = prod(primes)
    return Fraction(sum(m // p for p in primes), m)


def check_compression():
    # Compare tails by integer cross-products at every point of discontinuity.
    total = strict = cutoffs = 0
    for start in [3, 5, 11, 17, 29]:
        primes = [n for n in range(start, 130)
                  if all(n % k for k in range(2, isqrt(n)+1))][:10]
        for j in range(1, 6):
            b = primes[:j]
            db = weights(b)
            sb = sigma_reciprocals(b)
            for trial in subsets(primes):
                if sigma_reciprocals(trial) < sb:
                    continue
                total += 1
                strict += int(not set(b) <= set(trial))
                # Repeated prime factors are allowed in the larger integer.
                dm = weights(trial + trial[:1])
                assert dm[-1] >= db[-1]
                B, M = db[-1], dm[-1]
                residual = 0
                for x in sorted(set(dm) | set(db), reverse=True):
                    assert residual >= 0
                    cutoffs += 1
                    if dm[bisect_right(dm, x)-1] == x:
                        residual += (M // x) * B
                    if db[bisect_right(db, x)-1] == x:
                        residual -= (B // x) * M
                assert residual >= 0
    assert strict > 0
    print(f"compression: {total} inputs, {strict} with missing primes, "
          f"{cutoffs} comparisons")


def check_paths():
    # Distribution-free prefix argument for all interior cutoffs on examples.
    cases = 0
    for primes in [(3, 5, 7, 11, 13, 17), (11, 13, 17, 19, 23, 29, 31),
                   (29, 41, 59, 67, 71, 79, 83, 101)]:
        d = weights(primes)
        R = max(primes)
        B = prod(primes)
        for y in d:
            if R < y < B // (R*R):
                assert bisect_right(d, R*y)-bisect_right(d, y) >= comb(len(primes), 2)
                cases += 1
    print(f"crossing products: {cases} interior cutoffs")


def check_peeling():
    total = nonintegral = small = repeated = 0
    # Three large comparable primes can serve as replacements.
    for exps in product([1, 2], repeat=7):
        primes = (3, 5, 11, 13, 17, 19, 23)
        factors = [p for p, a in zip(primes, exps) for _ in range(a)]
        m = prod(factors)
        ds = weights(factors)
        for r in ds[1:]:
            removed = []
            rest = factors[:]
            J = 1
            while len(removed) < 3 and J*rest[-1] <= r:
                removed.append(rest.pop())
                J *= removed[-1]
            if not removed:
                continue
            total += 1
            nonintegral += int(r % J != 0)
            repeated += int(len(removed) > len(set(removed)))
            # Multiply both tail expressions by m/r.
            drest = weights(rest)
            lhs = sum((m//J)//d for d in drest if d*J > r)
            rhs = sum(m//d for d in ds if d > r)
            assert lhs <= rhs
            if 2*r >= J*primes[0]:
                continue
            small += 1
            alternatives = [p for p in primes if 2*p > removed[0] and J % p]
            core = weights([p for p in rest if p not in alternatives and J % p])
            constructed = [J//removed[0] * p * d
                           for p in alternatives for d in core if d > 1]
            assert len(set(constructed)) == len(constructed)
            assert all(m % d == 0 and d > r for d in constructed)
            assert sum(m//d for d in constructed) <= rhs
    assert nonintegral and repeated and small
    print(f"peeling: {total} cases, {nonintegral} nonintegral, "
          f"{repeated} with repetitions, {small} small cutoffs")


def check_lift():
    cases = 0
    # The proper sums on C=315 contain [3,306]. Enumerate all
    # proper divisors of C*A separately to test the endpoint bound.
    C = 315
    for a, b, c in product(range(3), repeat=3):
        f = [11]*a + [13]*b + [17]*c
        if prod(f) > 3000:
            continue
        A = prod(f)
        full = weights([3, 3, 5, 7] + f)[:-1]
        mask = 1
        for d in full:
            mask |= mask << d
        h = 3*sum(weights(f))
        width = sum(full)-2*h
        assert (mask >> h) & ((1 << (width+1))-1) == (1 << (width+1))-1
        assert A*C > width//2
        cases += 1
    print(f"lifting intervals: {cases} complete divisor lists")


if __name__ == "__main__":
    check_compression()
    check_paths()
    check_peeling()
    check_lift()
