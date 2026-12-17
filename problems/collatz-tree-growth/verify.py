"""Finite checks for the exact-weight spectrum. No limiting estimates inferred."""
from collections import Counter
from math import comb


def tree(a, k):
    leaves = {a: 0}
    for _ in range(k):
        leaves = {**{2*x: r for x,r in leaves.items()},
                  **{(2*x-1)//3: r+1 for x,r in leaves.items() if x % 3 == 2}}
    return leaves


def words(a, k):
    for mask in range(1 << k):
        steps = [j+1 for j in range(k) if (mask >> j) & 1]
        num = (a << k) - sum(3**j << (k-s) for j,s in enumerate(steps))
        leaf, rem = divmod(num, 3**len(steps))
        if not rem:
            yield leaf, len(steps)


def checks(k, roots):
    total = Counter()
    lo = [1 << k]*(k+1)
    hi = [0]*(k+1)
    count = 0
    for a in roots:
        if a % 3 == 0:
            continue
        leaves = tree(a, k)
        trial = list(words(a, k))
        assert len(trial) == len(leaves) and dict(trial) == leaves
        assert all(n*a > 0 for n in leaves)
        counts = Counter(r for x,r in leaves.items() if x % 3)
        for r in range(k+1):
            lo[r] = min(lo[r], counts[r])
            hi[r] = max(hi[r], counts[r])
        total.update(counts)
        count += 1
    print(k, count, lo, hi)
    return total


def correction(l, t):
    # All residues of h tested using a fixed pair X=Y.
    d, D = 2*l+2, 2*t+4
    M = 3**d
    E = 2*M
    block = [1]*(l-1)+[t-l+1]
    def numerator_mod(u):
        w = [2+2*u, 2-2*u+E*(u != 0)] + 2*block
        assert sum(w) == D+E*(u != 0) and min(w) > 0
        c = 0
        for j,g in enumerate(w):
            c = (pow(2,g,3*M)*c+3**j) % (3*M)
        return c
    c0 = numerator_mod(0)
    repair = {}
    for u in range(M):
        inc = numerator_mod(u)-c0
        assert inc % 3 == 0 and inc//3 % M not in repair
        key = inc//3 % M
        assert key == pow(2,2*t+2,M)*((pow(4,-u,3*M)-1)//3) % M
        repair[key] = u
    assert len(repair)==M and repair[0]==0
    for z in range(M):
        root = 1+3*z
        difference = (root << D)-c0-M
        assert difference % 3 == 0
        u = repair[difference//3 % M]
        assert (root*pow(2,D+E*(u!=0),3*M)-numerator_mod(u)-M) % (3*M) == 0
    print(l,t,M)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    print('depth roots minimum-by-weight maximum-by-weight')
    for k in range(8):
        totals = checks(k, range(3**(k+1)))
        assert all(totals[r] == 2*3**(k-r)*comb(k,r) for r in range(k+1))
    print('signed sample from -25 to 25')
    for k in (9, 12, 14):
        checks(k, range(-25, 26))
    print('block length, block sum, repairs tested')
    for l,t in ((1,4),(2,7),(3,13)):
        correction(l,t)
