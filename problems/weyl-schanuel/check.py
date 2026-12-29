"""Exact finite tests for the counting draft. Python 3.9+."""
from collections import defaultdict
from functools import lru_cache
from itertools import combinations, permutations, product
from math import comb, factorial, gcd

if not __debug__:
    raise SystemExit("Tests use assertions. Run without optimization.")


def elimination(n, cartan):
    def key(ij):
        i, j = ij
        if cartan:
            return (0 if i > j else 1 if i == j else 2, i, j)
        return (0 if i < j else 1 if i == n-1 else 2, i, j)

    @lru_cache(None)
    def ordered(word):
        rows = {i for i, j in word}
        cols = {j for i, j in word}
        assert rows == cols and len(rows) == len(word)
        for pos, (x, y) in enumerate(zip(word, word[1:])):
            if key(x) <= key(y):
                continue
            (i, j), (a, b) = x, y
            choices = [((y, x), 1)]
            if j == a:
                choices.append((((i, b),), 1))
            if i == b:
                choices.append((((a, j),), -1))
            coefs = defaultdict(int)
            for replacement, sign in choices:
                for basis, c in ordered(word[:pos] + replacement + word[pos+2:]):
                    coefs[basis] += c * sign
            return tuple((w, c) for w, c in coefs.items() if c)
        return ((word, 1),)

    total = 0
    for k in range(1, n+1):
        result = defaultdict(int)
        for subset in combinations(range(n), k):
            for perm in permutations(subset):
                sign = (-1)**sum(x > y for m,x in enumerate(perm) for y in perm[m+1:])
                for word in permutations(zip(subset, perm)):
                    total += 1
                    for basis, c in ordered(word):
                        if cartan:
                            if any(i != j for i, j in basis):
                                continue
                            assert len(set(basis)) == len(basis)
                        else:
                            if any(j > i+1 for i,j in basis):
                                continue
                            basis = tuple((i,j) for i,j in basis if i >= j)
                        result[basis] += sign*c
        # Keep the symmetrization denominator on both sides.
        if cartan:
            for subset in combinations(range(n), k):
                assert result[tuple((i,i) for i in subset)] == factorial(k)
        else:
            pivot = ((n-1, n-k),)
            assert result[pivot] == (-1)**(k-1)*factorial(k)
            for w,c in result.items():
                if c and w and w[0][0] == n-1 and w != pivot:
                    assert w[0][1] > n-k
    ordered.cache_clear()
    return total


def rows(n, q):
    all_rows = list(product(range(q), repeat=n))
    primitive = [x for x in all_rows if gcd(*x, q) == 1]
    index = q**n
    for p in range(2, q+1):
        if q % p == 0 and all(p % i for i in range(2, p)):
            index -= index//(p**n)
    assert index == len(primitive)
    count = 0
    for mat in product(range(q), repeat=n*n):
        if n == 2:
            a,b,c,d = mat
            det = a*d-b*c
        else:
            a,b,c,d,e,f,g,h,i = mat
            det = a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)
        if gcd(det, q) != 1:
            continue
        count += 1
        diff = [x - (j % (n+1) == 0) for j,x in enumerate(mat)]
        m = gcd(*diff,q)
        fixed = sum(all(sum(x[k]*diff[k*n+j] for k in range(n)) % q == 0
                        for j in range(n)) for x in all_rows)
        assert fixed <= q**(n-1)*m
    return count


def inversion():
    total = 0
    for n,p in product(range(2,16), (2,3,4,5,7,8,9,11,13,16,25,27)):
        weights = []
        for a in range(25):
            weights.append(sum((-1)**k*comb(n+1,k)*p**(n*(a-k))
                               for k in range(min(a,n+1)+1)))
            index = 1 if a == 0 else p**(n*a)-p**(n*(a-1))
            assert weights[-1] >= 0
            assert sum(comb(n+j-1,j)*weights[a-j] for j in range(a+1)) == index
            total += 1
    return total


if __name__ == "__main__":
    for n in range(1,6):
        total = elimination(n,False)
        assert total == elimination(n,True)
        print(f"Rank {n} passed both PBW orderings for {total} ordered inputs each.")
    for n, levels in [(2, range(2,13)), (3, [2,3])]:
        count = sum(rows(n,q) for q in levels)
        print(f"Rank {n} passed fixed-row and index tests for {count} invertible matrices.")
    print(f"Reeder inversion passed {inversion()} local coefficient tests.")
    print("All finite checks passed. The analytic argument requires a separate review.")
