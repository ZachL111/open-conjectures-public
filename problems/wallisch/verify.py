"""Classify odd primitive nondeficient N=p^a M with a+1 >= 2*tau(M)/3.

Run with python3 -I verify.py. The proof supplies the unbounded tail
bounds and exhaustive tree rules. All arithmetic here uses integers.
"""
from collections import Counter
from math import gcd, isqrt, prod
from itertools import product


def prime(n):
    return n >= 2 and all(n % k for k in range(2, isqrt(n)+1))


def append(A, B, q, b):
    """Multiply A/B by sigma(q^b)/q^b and reduce."""
    num = A*((q**(b+1)-1)//(q-1))
    den = B*q**b
    g = gcd(num, den)
    return num//g, den//g


def lower_root(u, v, k):
    """Integer lower bound on (u/v)^(1/k), capped downward at 2^256."""
    assert min(u, v, k) > 0
    x = u//v
    if x < 2:
        return x
    if x.bit_length() > 256*k:
        assert (2**256)**k <= x
        return 2**256
    hi = 1 << ((x.bit_length()+k-1)//k)
    lo = hi >> 1
    while hi-lo > 1:
        z = (lo+hi)//2
        if z**k <= x:
            lo = z
        else:
            hi = z
    assert lo**k <= x < (lo+1)**k
    return lo


def closes(p, d, A, B, L, b=0, U=None):
    """Discard a whole range by proving v(F) cannot eventually exceed 1.

    Without b, the remaining primes are at least L. With b, first
    append any q^t with L<=q<=U and t>=b. In that case use a uniform
    upper bound on v(F*q^t) and uniform lower bounds for later primes.
    """
    if b:
        U = L if U is None else U
        assert U >= L >= 3
        u, v = A*L, B*(L-1)
        h, j = p*(A+1)*U**(b+1), U-1
        last = L
        if d == 1 and p*L == 15 and b >= 4:
            assert U == L
            last = 15  # next prime >= 17 by the two small root tests
    else:
        assert U is None
        u, v = A, B
        h, j = p*(A+1), 1
        last = L-2
    # u/v is initially an upper bound for the ratio at this prefix.
    # Multiplying by upper bounds on the remaining index factors
    # gives an upper bound for each longer prefix.
    if u >= v:
        return False
    for i in range(1, 9):
        power = p**(2*d*2**i)
        y = 0
        if not b or power >= U**3:
            y = lower_root(power**(b+1) * j**3, h**3, 3*i)
        # From position i onwards, sum(1/q_j) < 2/(y-1).
        if i >= 3 and y > 3 and u*(y-1) <= v*(y-3):
            counts['tail at i='+str(i)] += 1
            return True
        lower = max(y, last+2)
        lower |= 1  # round up to an odd integer
        u *= lower
        v *= lower-1
        if u >= v:
            return False
        last = lower
    # This safeguard never excludes an input.
    raise AssertionError('tail rule needs further terms')


def representation(E, ds):
    """Find a subset summing to E, for the fifteen survivors."""
    if E == 0:
        return ()
    for i in reversed(range(len(ds))):
        if sum(ds[:i+1]) < E:
            return None
        if ds[i] <= E:
            small = representation(E-ds[i], ds[:i])
            if small is not None:
                return small+(ds[i],)
    return None


def check_candidate(p, F, k):
    fac = F+((p, k),)
    assert all(prime(x) and e >= 1 for x, e in fac)
    assert len(set(x for x, e in fac)) == len(fac)
    n = prod(x**e for x, e in fac)
    ds = [1]
    for x, e in fac:
        ds = [m*x**j for m in ds for j in range(e+1)]
    assert len(set(ds)) == len(ds)
    assert all(n % d == 0 for d in ds)
    E = sum(ds)-2*n
    assert E > 0
    for x, e in fac:
        m = n//x
        assert sum(y for y in ds if m % y == 0) < 2*m
    D = prod(e+1 for x, e in F)
    assert len(ds) == (k+1)*D and 3*(k+1) >= 2*D
    witness = representation(E, sorted(ds)[:-1])
    assert witness is not None and sum(witness) == E
    assert len(set(witness)) == len(witness)
    assert all(y < n and n % y == 0 for y in witness)
    assert sum(u for u in ds if u != n and u not in witness) == n
    assert all(sum(y for y in ds if m % y == 0) < 2*m for m in ds if m < n)
    candidates.append((n, p, k, D, E, witness))


def visit(p, F, d, A, B, qstart):
    counts['nodes'] += 1
    assert gcd(A, B) == 1 and A != B
    assert d == prod(e+1 for q, e in F)
    if (p*(A+1))**3 <= p**(2*d):
        counts['small numerator'] += 1
        return
    if A > B:
        # k is the unique exponent for crossing at the current prefix.
        k = 1
        while A > p**(k+1)*(A-B):
            k += 1
        assert p**k*(A-B) < A <= p**(k+1)*(A-B)
        # Any continuation would need a+1 >= 4d/3 and a <= k.
        assert 3*(k+1) < 4*d
        if 3*(k+1) >= 2*d:
            check_candidate(p, F, k)
        return
    # A<B implies F is a proper prefix and the stronger bound applies.
    if (A+1)**6 * p**3 <= p**(4*d):
        counts['small proper numerator'] += 1
        return
    # p^(a-1)*F*q must be deficient and a+1 >= 4d/3.
    z = p**((4*d+2)//3-1)
    qlo = A*(z-1)//(z*(B-A)+A)+1
    q = max(qstart, qlo) | 1
    while not closes(p, d, A, B, q):
        if q > 100 and closes(p, d, A, B, q, 1, 2*q):
            counts['dyadic block'] += 1
            q = 2*q+1
            continue
        if closes(p, d, A, B, q, 1):
            counts['single base'] += 1
            q += 2
            continue
        if q != p and prime(q):
            counts['individual primes'] += 1
            b = 1
            while True:
                C, D = append(A, B, q, b)
                depth = d*(b+1)
                z = p**((2*depth+2)//3-1)
                if z*(C-D) >= C:
                    counts['exponent crossing'] += 1
                    break
                if closes(p, d, A, B, q, b):
                    counts['exponent tail'] += 1
                    break
                visit(p, F+((q,b),), depth, C, D, q+2)
                b += 1
        q += 2
    counts['prime tail'] += 1


def stress():
    """Check the exponent bound and try to eliminate known valid suffixes."""
    count = 0
    for i in range(1, 7):
        for es in product(range(1, 7), repeat=i):
            assert i*(prod(e+1 for e in es)-1) >= (2**i-1)*sum(es)
            count += 1
    print('exponent tuples tested', count)
    prefixes = positions = 0
    for n, p, a, d, E, w in candidates:
        m = n//p**a
        q = 2
        fac = {}
        while q*q <= m:
            while m % q == 0:
                m //= q
                fac[q] = fac.get(q, 0) + 1
            q += 1
        if m > 1:
            fac[m] = 1
        assert p not in fac and d == prod(e+1 for e in fac.values())
        for flags in product((0, 1), repeat=len(fac)):
            A, B, D = p, 2*(p-1), 1
            R = []
            for keep, (q, e) in zip(flags, fac.items()):
                if keep:
                    A, B = append(A, B, q, e)
                    D *= e+1
                else:
                    R.append(q)
            prefixes += 1
            assert (A+1)**(d//D) > p**a
            assert p**a*(A-B) < A
            if not R:
                continue
            assert R == sorted(R)
            assert not closes(p, D, A, B, R[0])
            for j, q in enumerate(R, 1):
                positions += 1
                assert ((q+1)**j*p*(A+1))**3 > p**(2*D*2**j)
            for b in range(1, fac[R[0]]+1):
                assert not closes(p, D, A, B, R[0], b)
                if R[0] > 100:
                    assert not closes(p, D, A, B, R[0], b, 2*R[0])
    print('unitary divisors tested', prefixes)
    print('prime positions tested', positions)


def main():
    # W_i grows by a factor greater than two for i >= 3.
    assert 3**8 > 2**9
    # p>=5 and 3 does not divide M. Use W4>30 at p=5 and >50 at p>=7.
    assert 5**29 > 6**3*30**12 and 7**29 > 8**3*50**12
    assert 6*10*12*27*8 > 7*11*13*29*5
    assert 4*6*10*47*12 > 5*7*11*49*7
    # p>=7 and 3^b||M. Handle b=1 and then
    # 64 p^(4b-5) < 3^(6b+6) for b>=2.
    assert 4*5*7 < 3*4*12 and 7**13 > 8**12
    assert 64*191**3 >= 3**18
    assert 64*7**39 >= 3**72 and 7**4 > 3**6
    # If (p,q)=(3,5) or (5,3), q^b with b>=4, any further
    # prime <=13 gives a forbidden crossing since a>=6.
    for p, q in ((3,5),(5,3)):
        A, B = append(p, 2*(p-1), q, 4)
        assert p**6*(14*A-13*B) >= 14*A
    for p in range(7, 191, 2):
        if prime(p):
            for b in range(2, 11):
                A, B = append(p, 2*(p-1), 3, b)
                visit(p, ((3,b),), b+1, A, B, 5)
    b = 1
    while not closes(5, 1, 5, 8, 3, b):
        A, B = append(5, 8, 3, b)
        visit(5, ((3,b),), b+1, A, B, 7)
        b += 1
    assert b == 4
    print('p = 5 tails covered from b =', b)
    assert not candidates
    print('p >= 5 counts', dict(counts))
    counts.clear()
    visit(3, (), 1, 3, 4, 5)
    print('p = 3 counts', dict(counts))
    print('N p a tau(M) excess witness')
    for row in sorted(candidates):
        print(*row)
    assert len(candidates) == 15 and all(t[1] == 3 for t in candidates)
    print('total', len(candidates))
    print('equal divisor counts', sorted(n for n,p,k,d,E,w in candidates if k+1 == d))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions to run this verification.')
    counts = Counter()
    candidates = []
    main()
    stress()
