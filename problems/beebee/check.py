"""Exact finite checks for the saturated disjoint covering manuscript.

Python 3.9+, standard library. The proof does not depend on this program.
"""
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial, gcd, lcm


def require(condition, *details):
    if not condition:
        raise AssertionError(details)


def constants():
    def exp_lower(x, n):
        return sum(x**j/factorial(j) for j in range(n+1))
    # log 2 < 3/4 and log 3 < 6/5
    require(exp_lower(Q(3, 4), 3) > 2)
    require(exp_lower(Q(6, 5), 4) > 3)
    v = 14+2*Q(6, 5)
    require((v*v+4*v+8)/3 < 120)
    require(7**4 < 2*6**4 and 5**4 < 3*4**4)
    require(3*35**4 < 5*10**6)
    # At u=log p=600, (3u)^30 < exp(u/2) and 30/u < 1/2.
    require(1800 < exp_lower(Q(10), 10) and Q(30, 600) < Q(1, 2))
    require(7**3*5*10**6*16 < 3*10**10)
    # e>2, X>=exp(600), X<=2 exp(600).
    require(16*3*10**10 < 2**46)
    require(8 < 2**(1460-254-1200))
    require(4 < 2**(1500-1460))
    print("All explicit constant comparisons pass.")


def phi(n):
    return sum(gcd(i, n) == 1 for i in range(1, n+1))


def divisors(n):
    return [d for d in range(1, n+1) if n % d == 0]


def coset_mask(n, d, a):
    return sum(1 << i for i in range(a, n, d))


def compression():
    tested = 0
    for n in (1, 2, 3, 4, 6, 8, 9, 12):
        divs = divisors(n)
        phis = {d: phi(d) for d in divs}
        cosets = {n//d: [coset_mask(n, d, a) for a in range(d)] for d in divs}
        for U in range(1, 1 << n):
            tested += 1
            volume = bin(U).count("1")
            D = [s for s in divs if any(c & U == c for c in cosets[s])]
            require(sum(phis[d] for d in D) <= volume)
            require(sum(D)*phis[n] <= n*volume)
            for k in (2, 3, 4):
                direct = sum(gcd(*T) for T in product(D, repeat=k))
                indirect = sum(phis[v]*sum(s % v == 0 for s in D)**k
                               for v in divs)
                require(direct == indirect, n, U, k)
                # C(3,k) <= 3 (2k)^(2k) by concavity of t^(1/k).
                require(direct <= 3*(2*k)**(2*k)*volume)
    print(f"Compression and conditional gcd sums on {tested} nonempty sets pass.")


def exponent_tuples():
    tested = 0
    for k in range(2, 6):
        for ell in range(1, 6):
            profiles = set()
            for exps in product(range(ell+1), repeat=k):
                if max(exps) != ell:
                    continue
                profile = tuple(sorted(sum(1 << j for j, e in enumerate(exps)
                                           if e >= z) for z in range(1, ell+1)))
                require(profile not in profiles and profile[0] > 0)
                profiles.add(profile)
                tested += 1
            require(len(profiles) == (ell+1)**k-ell**k)
            require(len(profiles) <= comb(ell+2**k-2, ell))
    print(f"Level-set injection on {tested} exponent tuples passes.")


def graph_test():
    tested = 0
    for n in range(1, 7):
        edges = [(i, j) for j in range(n) for i in range(j)]
        for mask in range(1 << len(edges)):
            earlier = [0]*n
            for h, (i, j) in enumerate(edges):
                if mask & (1 << h):
                    earlier[j] |= 1 << i
            # Direct independent-set optimum on every induced subset.
            alpha = [0]*(1 << n)
            for subset in range(1, 1 << n):
                j = subset.bit_length()-1
                rest = subset ^ (1 << j)
                alpha[subset] = max(alpha[rest], 1+alpha[rest & ~earlier[j]])
            t = alpha[-1]
            ranks = sorted(bin(v).count("1") for v in earlier)
            require(all(w >= i//t for i, w in enumerate(ranks)), n, mask)
            tested += 1
    print(f"Rank bound for {tested} ordered graphs through six vertices passes.")


def family_test(n, family):
    """Residue scan and exact conditional mass identities."""
    primes = [p for p in (2, 3, 5, 7, 11) if n % p == 0]
    branches = []
    for m, a in family:
        require(n % m == 0 and 0 <= a < m)
        factors = [p for p in primes if m % p == 0]
        p = max(factors)
        d = m
        while d % p == 0:
            d //= p
        branches.append((m, a, p, d, len(factors)-1))
    N = [sum(x % m == a for m, a in family) for x in range(n)]
    t = max(N)
    if not t:
        return 0
    require(sum(N) == sum(n//m for m, a in family))
    scaled_f = 0
    scaled_tail = 0
    initial_free = 0
    for x in range(n):
        active = {}
        prefix_free = True
        late = 0
        for m, a, p, d, w in branches:
            if p <= 3 and x % m == a:
                prefix_free = False
            if (x-a) % d:
                continue
            active[p] = min(w, active.get(p, w))
            scaled_f += n//(m//d)
            if p > 3:
                late += n//(m//d)
        require(all(w >= i//t for i, w in enumerate(sorted(active.values()))))
        if t == 1:
            for m, a, p, d, w in branches:
                if (x-a) % d == 0:
                    require(all(d % r == 0 for r in active if r < p))
            if prefix_free:
                scaled_tail += late
                initial_free += 1
            else:
                require(late == 0)
    require(scaled_f == n*sum(N))
    if t == 1:
        require(scaled_tail == n*(initial_free-N.count(0)))
    return t


def checks_families():
    tested = 0
    disjoint = 0
    moduli = (2, 3, 5, 6, 10)
    for options in product(*(range(-1, m) for m in moduli)):
        f = [(m, a) for m, a in zip(moduli, options) if a >= 0]
        t = family_test(30, f)
        tested += 1
        disjoint += t <= 1
    print(f"All {tested} families on moduli {moduli} pass ({disjoint} disjoint).")
    # Every layer active at zero, with complete and empty graph extremes.
    primes = (2, 3, 5, 7, 11)
    chain = []
    n = 1
    for p in primes:
        chain.append((n*p, n))
        n *= p
    require(family_test(n, chain) == 1)
    require(family_test(n, chain*3) == 3)
    require(family_test(n, [(p, 0) for p in primes]) == len(primes))
    # Prime powers and multiple compatible classes within a layer.
    extended = [(4, 1), (12, 4), (36, 12), (180, 36),
                (900, 180), (6300, 900)]
    require(family_test(6300, extended) == 1)
    print("Long chains, repetitions, prime powers and coprime examples pass.")


def main():
    constants()
    compression()
    exponent_tuples()
    graph_test()
    checks_families()


if __name__ == "__main__":
    main()
