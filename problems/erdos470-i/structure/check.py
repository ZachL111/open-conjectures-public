"""Odd weird numbers on the bases 315 and 1155. Integer computations only."""
from math import isqrt, prod
from collections import Counter
from bisect import bisect_left

if not __debug__:
    raise RuntimeError("This proof checker requires Python assertions.")


def prime(q):
    return q >= 2 and all(q % k for k in range(2, isqrt(q)+1))


def primes_through(n):
    table = bytearray(b'\1') * (n+1)
    for q in range(2, isqrt(n)+1):
        if table[q]:
            table[q*q:n+1:q] = b'\0' * (1 + (n-q*q)//q)
    return [q for q in range(2, n+1) if table[q]]


primes = primes_through(200000)


def interval_primes(l, u):
    i = bisect_left(primes, l)
    while i < len(primes) and primes[i] <= u:
        yield primes[i]
        i += 1
    for p in range(max(l, 200001), u+1):
        if prime(p):
            yield p


def divisors(n):
    return [k for k in range(1,n+1) if n % k == 0]


def subset_bits(D, cutoff=0):
    s = 1
    for c in D:
        if not cutoff or c < cutoff:
            s |= s << c
    return s if not cutoff else s & ((1 << cutoff)-1)


def base_checks(h):
    ds = divisors(h)
    s = sum(ds[:-1])
    assert h - s == 6
    assert subset_bits(ds[:-1]) == (1 << (s+1)) - 1 - 4 - (1 << (s-2))
    for p in ds:
        if prime(p):
            u = sum(divisors(h*p))-2*h*p
            assert 0 < u < h and (subset_bits(ds[:-1]) >> u) & 1
    for p in interval_primes(3, (h-3)//3):
        if h % p:
            u = sum(ds)-6*p
            assert 0 < u < h*p and (subset_bits(ds) >> u) & 1
    if h == 315:
        # The one prime just past the basic cutoff needing separate treatment.
        p = 307
        extra = ds + [p*x for x in ds[:-1]]
        t = sum(extra)
        assert subset_bits(extra) == (1 << (t+1)) - 1 - 4 - (1 << (t-2))
        assert all((subset_bits(ds) >> r) & 1 or
                   (subset_bits(ds) >> (r+p)) & 1 or
                   (subset_bits(ds) >> (r+2*p)) & 1 for r in range(p))


def pair_checks(h, p, q):
    ds = divisors(h)
    sig = sum(ds)
    A = 48*h
    assert p < q < 2*p and p <= sig - 6 and q <= sig and 28*p <= A
    # Three small layers have spacing at most six.
    coins = sorted(d*x for x in (1,p,q) for d in ds)
    subtotal = 0
    for d in coins:
        assert d <= subtotal + 6
        subtotal += d
    assert subtotal == sig*(1+p+q)
    # End intervals for a full layer of proper coefficients at pq.
    assert subtotal - 2*A + 1 >= 2*p*q
    m = h*p*q
    s = (sig*(1+p)*(1+q) - m)
    assert s >= 2*A + 6
    # Repeat either prime. Test complete residues using the other two layers.
    for r, t in ((p, q), (q, p)):
        B = sig*(1+t)
        S = subset_bits(ds)
        bits = 0
        for a in range(30):
            if S >> a & 1:
                shift = (a*t) % r
                bits |= S << shift
        mask = (1 << r)-1
        folded = 0
        while bits:
            folded |= bits & mask
            bits >>= r
        assert folded == mask and r*A+B <= s-A+1


def search(h, pmin, k):
    R = (h-3)//3
    D = divisors(h)
    cutoff = 48*h
    base_checks(h)
    counts = Counter()
    maxima = Counter()
    pairs = set()
    holes = tuple(range(6, cutoff, 12))
    initial = subset_bits(D, cutoff)

    def add(mask, p):
        if p < cutoff:
            for d in D:
                if p*d >= cutoff:
                    break
                mask |= mask << (p*d)
            mask &= (1 << cutoff)-1
        return mask

    # An exponent entry (e, free) means exactly e or all integers at least e.
    def walk(P, box, bits, H):
        depth = len(P)
        counts['nodes'] += 1
        if not H:
            return
        if depth >= 2 and P[:2] not in pairs:
            pairs.add(P[:2])
            pair_checks(h,*P[:2])
        t = prod(p**e for p, (e, _) in zip(P, box))
        v = R * prod((p**(e+1)-1)//(p-1) for p, (e, _) in zip(P, box))
        u = (R+1)*t - v
        if u <= 0:
            assert -6*u > max(H) or u == 0
            counts['nondeficient'] += 1
            return
        a = R
        b = 1
        candidates = []
        for i, (p,(e,free)) in enumerate(zip(P, box)):
            if free:
                a *= p
                b *= p-1
                candidates.append((p**(e+1),i))
            else:
                a *= (p**(e+1)-1)//(p-1)
                b *= p**e
        gap = (R+1)*b - a
        def split():
            counts['split'] += 1
            _,i = min(candidates)
            e = box[i][0]
            maxima['exponent'] = max(maxima['exponent'],e+1)
            for sub in ((e,False),(e+1,True)):
                walk(P,box[:i]+(sub,)+box[i+1:],bits,H)
        if gap <= 0:
            split()
            return
        if depth == k:
            counts['deficient'] += 1
            return
        nleft = k-depth
        upper = nleft*(R+1)*b//gap
        lower = (P[-1]+1) if P else pmin
        if nleft == 1:
            lower = max(lower, (v-max(H)//6+u-1)//u)
            if candidates and upper-lower>200000:
                split()
                return
        maxima['prime_bound'] = max(maxima['prime_bound'],upper)
        for p in interval_primes(lower,upper):
            if nleft > 1:
                # Successive primes are at least p,p+2,... .
                top = prod(p+2*j for j in range(nleft))
                bot = prod(p+2*j-1 for j in range(nleft))
                if a*top <= (R+1)*b*bot:
                    break
            y = add(bits,p)
            J = tuple(u for u in H if not (y >> u)&1) if depth >= 1 else H
            if depth == 1 and (P[0],p) not in pairs:
                pairs.add((P[0],p))
                pair_checks(h,P[0],p)
            counts[depth+1] += 1
            if J:
                walk(P+(p,),box+((1,True),),y,J)
    walk((),(),initial,holes)
    print('base',h,'tail primes at most',k)
    print('pairs',len(pairs),'largest p,q',max(p for p,q in pairs),max(q for p,q in pairs))
    print('counts',sorted(counts.items(),key=lambda x:str(x[0])))
    print('maxima',sorted(maxima.items()))


def two_prime_deficiency():
    # u(315 p^a q^b)=6 would imply a ratio greater than 105-1/10000.
    count = 0
    def visit(p,q,x,y):
        nonlocal count
        count += 1
        a = 105*p**x[0]*q**y[0]
        b = 104*((p**(x[0]+1)-1)//(p-1))*((q**(y[0]+1)-1)//(q-1))
        assert a-b != 1
        if a<=b or (not x[1] and not y[1]):
            return
        c,d = 104,1
        for r,(e,free) in ((p,x),(q,y)):
            if free:
                c*=r; d*=r-1
            else:
                c*=(r**(e+1)-1)//(r-1); d*=r**e
        if (105*d-c)*p**x[0]*q**y[0]>d:
            return
        if x[1] and (not y[1] or p**x[0] <= q**y[0]):
            visit(p,q,(x[0],False),y)
            visit(p,q,(x[0]+1,True),y)
        else:
            visit(p,q,x,(y[0],False))
            visit(p,q,x,(y[0]+1,True))
    assert 1040000*211**2 < 1049999*210**2
    assert 1040000*107*6000 < 1049999*106*5999
    for p in interval_primes(107,210):
        for q in interval_primes(p+1,5999):
            if 1040000*p*q <= 1049999*(p-1)*(q-1):
                break
            visit(p,q,(1,True),(1,True))
    print("Two-prime deficiency boxes",count)


def small_checks():
    s105=subset_bits(divisors(105))
    assert all(any(s105>>n&1 for n in range(i,193,13)) for i in range(13))
    two_prime_deficiency()
    s = sum(divisors(1365)[:-1])
    B = subset_bits(divisors(1365)[:-1])
    assert B == (1 << (s+1)) - 1 - 4 - (1 << (s-2))
    for p in (3,5,7):
        u = sum(divisors(1365*p))-2*1365*p
        assert 0<u<1365 and (B>>u)&1
    assert [p for p in interval_primes(305,311)] == [307,311]
    assert [p for p in interval_primes(1145,1151)] == [1151]
    for h,init in ((315,[311,313]),(1155,[1151,1153,1163])):
        assert list(interval_primes(init[0],init[-1]))==init
        for l in range(1,len(init)+1):
            P=init[:l]
            assert 2*h*prod(p-1 for p in P)-(2*h-6)*prod(P) >= (41 if l == 2 else 30)
    assert 630*310*312*330-624*311*313*331 >= 30
    assert list(interval_primes(311,331))==[311,313,317,331]
    for fixed in (311,313,317):
        others = [q for q in (311,313,317) if q != fixed]
        assert 630*fixed*prod(p-1 for p in others)-624*(fixed+1)*prod(others) < 0
        assert 624*(fixed+1)*prod(p*p+p+1 for p in others)>630*fixed*prod(p*p for p in others)
        assert 630*(fixed-1)*prod(others)-624*fixed*prod(p+1 for p in others)>=30


if __name__ == '__main__':
    small_checks()
    search(315,311,5)
    search(1155,1151,4)
