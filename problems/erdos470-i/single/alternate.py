"""Second exact check, based on the repunit classification in the text.

This calculation does not use prime-base spacing or a cutoff for
higher powers in small-q cases. The first check handles that range
without using the repunit classification.
"""
from fractions import Fraction as R
from math import prod


def trial_table(limit):
    primes = [2]
    for x in range(3, limit, 2):
        for r in primes:
            if r*r > x:
                primes.append(x)
                break
            if x % r == 0:
                break
    return primes


def sum_digits(n, k):
    out = 0
    while k:
        out = n*out + 1
        k -= 1
    return out


def duplicate_search(all_odd):
    # Unequal residues certify unequal values. No primality of the
    # modulus is required. Find the admissible prefix by bisection.
    base_limit = 10**6
    cap = 10**282
    modulus = 2**127 - 1
    seen = set()
    long_count = 0
    for ell in all_odd:
        if sum_digits(3, ell) >= cap:
            break
        low, high = 0, len(all_odd)
        while low < high:
            mid = (low + high)//2
            p = all_odd[mid]
            if p < base_limit and sum_digits(p, ell) < cap:
                low = mid + 1
            else:
                high = mid
        count = low
        if ell > 47:
            long_count += count
        for p in all_odd[:count]:
            # p**ell - 1 divisible by p-1, quotient reduced modulo modulus
            value = (pow(p, ell, (p-1)*modulus) - 1)//(p-1)
            assert value not in seen
            seen.add(value)
    assert len(seen) == 1141232 and long_count == 42274
    print("Distinct residues, longer lengths", len(seen), long_count)


def small_supports(all_odd):
    # All even exponents use a prime repunit value, except 3^4 at q=11.
    by_value = {11: {3: R(121, 81)}}
    for p in all_odd:
        if p*p > 10000:
            break
        for ell in all_odd:
            v = sum_digits(p, ell)
            if v >= 10000:
                break
            by_value.setdefault(v, {})[p] = R(v, p**(ell-1))

    # Precompute all possible prime predecessors under a different cutoff.
    limit = 2**19
    mersennes, by_prime = {}, {}
    for p in all_odd:
        if p+1 > limit:
            break
        odd = p+1
        while not odd % 2:
            odd //= 2
        if odd == 1:
            mersennes[p] = R(p+1, p)
        else:
            by_prime.setdefault(odd, {})[p] = R(p+1, p)
    tested = 0
    cubics = set()
    for q in all_odd:
        if q >= 10000:
            break
        tested += 1
        local = mersennes.copy()
        for p in local:
            rest = p*p+1
            while not rest % q:
                rest //= q
            if rest == 2:
                cubics.add((p, q))
                local[p] *= R(p*p+1, p*p)
        power = 1
        # For fixed q^b, the remaining reciprocal successor sum
        # is 1/(2^i q^b) where i is the last admissible dyadic index.
        tail = R(0)
        while 2*power <= limit:
            if power > 1:
                local.update(by_prime.get(power, {}))
            i = (limit//power).bit_length()-1
            tail += R(1, (1 << i)*power)
            power *= q
        tail += R(q, (q-1)*power)
        for p, value in by_value.get(q, {}).items():
            if value > local.get(p, 1):
                local[p] = value
        loss = tail * R(limit+1, limit)
        assert 0 < loss < 1
        upper = prod(local.values())/(1-loss)
        assert upper/local.get(q, 1) < R(97,50)
        if q not in (3, 31):
            assert upper < R(97,50)
        if q == 31:
            forced = [p for p in local if upper < 2*local[p]]
            assert {3, 5, 7, 31, 61, 127, 991} <= set(forced)
            assert local[5] == R(31,25)
    assert cubics == {(3, 5), (7, 5)}
    print("Admissible cubics", sorted(cubics))
    assert tested == 1228
    print("Small supports via classified repunits", tested)


def exact_divisors():
    ds = [1]
    for p in (3, 7, 31, 61, 127, 991):
        ds += [x*p for x in ds]
    ds += [x*p for x in ds for p in (5,25)]
    n = max(ds)
    subset = {1,3,35,217,215047,9439275}
    rest = set(ds)-subset-{n}
    assert len(ds)==len(rest)+7 and sum(rest)==n
    # Divisor sums by a sieve over the entire small-parameter interval.
    sigma = [0]*112
    for d in range(1,112):
        for j in range(d,112,d):
            sigma[j] += d
    assert [n for n in range(1,112,2) if abs(sigma[n]-2*n)==2] == [3]
    print("Anchor divisors, small odd integers", len(ds), len(range(1,112,2)))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable Python assertions")
    odd = trial_table(10**6)[1:]
    assert len(odd) == 78497
    exact_divisors()
    small_supports(odd)
    duplicate_search(odd)
