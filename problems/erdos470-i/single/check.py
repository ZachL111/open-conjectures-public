"""Exact finite checks. Run with python3 -IB check.py, Python 3.9 or later."""
from fractions import Fraction as F
from heapq import merge
from math import isqrt, prod


def sieve(n):
    a = bytearray(b'\1') * (n + 1)
    a[0] = a[1] = 0
    for p in range(2, isqrt(n) + 1):
        if a[p]:
            a[p*p::p] = bytes((n-p*p)//p+1)
    return [p for p in range(2, n+1) if a[p]]


def repunit(p, length):
    return (p**length - 1)//(p-1)


def every_small_q():
    # No repunit conjecture is needed here.
    B = 20000
    U = 1000000
    primes = sieve(U)
    small = [p for p in primes if 3 <= p < B]
    qs = [p for p in primes if 3 <= p < 10000]
    table = set(primes)
    tested = lengths = hits = linear = 0
    tallies = []
    for q in qs:
        # Sum of reciprocals of all 2^a*q^b, a>=1, b>=0.
        tail = F(q, q-1)
        local = {}
        power = 1
        while 2*power <= U:
            v = 2*power
            while v <= U:
                tail -= F(1, v)
                p = v - 1
                if p in table and p > 2:
                    linear += 1
                    local[p] = F(p+1, p)
                    if p & (p+1) == 0:
                        t = (p*p + 1)//2
                        while t % q == 0:
                            t //= q
                        if t == 1:
                            local[p] *= F(p*p + 1, p*p)
                v *= 2
            power *= q
        # For p+1>U, (1+1/p+...) = (1-1/p)^(-1).
        lost = tail * F(U, U-1)
        for ell in qs:
            if ell >= q:
                break
            if (q-1) % ell:
                continue
            lengths += 1
            # At most 1/B for the first omitted base and a geometric
            # tail <=2/B^2 by repunit spacing.
            lost += F(1, B) + F(2, B*B)
            for p in small:
                tested += 1
                if p % q == 1 or pow(p, ell, q) != 1:
                    continue
                if p*p >= q and pow(p,ell,q*q) != 1:
                    continue
                s = repunit(p,ell)
                t = s
                while t % q == 0:
                    t //= q
                if t == 1:
                    hits += 1
                    local[p] = max(local.get(p,1), F(s,p**(ell-1)))
        assert 0 <= lost < 1
        upper = prod(local.values())/(1-lost)
        coprime = upper/local.get(q,1)
        assert coprime < F(97,50)
        if q not in (3,31):
            assert upper < F(97,50)
        if q == 31:
            # Omitting a whole factor multiplies this upper estimate by its inverse.
            for p in (3, 5, 7, 31, 61, 127, 991):
                assert upper / local[p] < 2
            assert local[5] == F(31,25)
        tallies.append((q,coprime,upper))
    print("Small odd divisor-sum primes", len(qs))
    print("Linear tests passed", linear)
    print("Lengths, odd bases tested, hits", lengths, tested, hits)
    for q in (3,31):
        _,c,u = next(t for t in tallies if t[0] == q)
        print("q, coprime and general upper in millionths (ceiling)",
              q, -(-1000000*c//1), -(-1000000*u//1))
    print("Largest q for coprime upper",max(tallies,key=lambda t:t[1])[0])


def anchor():
    pp = {3:1, 5:2, 7:1, 31:1, 61:1, 127:1, 991:1}
    n = prod(p**a for p,a in pp.items())
    sigma = prod(repunit(p,a+1) for p,a in pp.items())
    ds = (9439275, 215047, 217, 35, 3, 1)
    assert all(0<d<n and n%d==0 for d in ds)
    assert len(set(ds)) == len(ds) and sum(ds) == sigma-2*n
    print("Anchor, excess, certificate length", n, sigma-2*n,len(ds))


def collisions():
    # Distinct odd prime bases; at least one length <= 47.
    limit = 10**6
    bound = limit**47
    assert 3**600 > bound
    bases = sieve(limit)[1:]

    def by_length(ell):
        for p in bases:
            v = repunit(p, ell)
            if v >= bound:
                break
            yield v, ell

    records = merge(*(by_length(k) for k in sieve(600)[1:]))
    prev = short = long = 0
    for v, ell in records:
        assert v > prev
        prev = v
        if ell <= 47:
            short += 1
        else:
            long += 1
    assert short == 14*len(bases)
    assert 5**22*limit > 8**22
    print("Short repunits, long comparisons, collisions", short, long, 0)


def logarithm_box(x):
    # atanh expansion for x>=1, remainder bounded by a geometric series.
    assert x >= 1
    z = (x-1)/(x+1)
    n = 48
    partial = 2*sum(z**(2*i+1)/(2*i+1) for i in range(n))
    remainder = 2*z**(2*n+1)/((2*n+1)*(1-z*z))
    return partial, partial+remainder


def height_constants():
    u, j = F(15,8), F(1463,2000)
    assert (1+j*(u-1)/2)**8 < F(3,4)*(u*(1-F(4,55**2)))**4
    lo2, hi2 = logarithm_box(F(2))
    lo3, hi3 = logarithm_box(F(3))
    lo5, hi5 = logarithm_box(F(5))
    _, hiu = logarithm_box(u)
    _, inverse = logarithm_box(1/(u-1))
    budget = 2*hiu + 2*(u/(u-1)*hiu + inverse) - F(483,100)
    expense = hi3 + max(0, hi3+budget)
    assert expense < F(793,500)
    total = hi2 + expense
    assert total < F(57,25)
    assert (29*(j-F(2,3))-F(2,3))*6*lo5 > F(57,25)
    assert (53*(j-F(2,3))-2)*lo5 > F(57,25)
    assert F(2,3)*29*lo5 > 9
    print("Local score, budget and two height inequalities checked")


def bounds():
    M = prod(F(2**a,2**a-1) for a in (2,3,5,7,13,17,19,31)) * F(2**32,2**32-1)
    assert 2**11 -1 == 23*89 and 2**23 -1 == 47*178481
    assert 2**29 -1 == 233*1103*2089
    assert (127**2+1)//2 < 10000
    # Cubic upgrades at Mersenne bases of exponent at least 13.
    C = F(1,3*4**11)
    extra = F(4,10**6)
    # p=5 above q=10000. G_7(5)=19531 is the only case below 100000.
    q = repunit(5,7)
    assert q == 19531 and repunit(5,5) < 10000 < 100000 < repunit(5,11)
    assert 2*q-1 == 11*53*67 and (4*q-1)%3 == 0
    Q = F(1,q-1)-F(3,4*q)
    L = F(991,500)
    for u,shortfall in ((F(9,8),F(1,10000)),
                        (F(5,4),Q),(F(5,4),F(1,100000))):
        v = M*u / (1-C-extra-shortfall)
        assert v < L
        print("Large-q index upper in billionths (ceiling)", -(-10**9*v//1))
    count = 0
    for n in range(1,112,2):
        sigma = sum(d for d in range(1,n+1) if n%d == 0)
        assert abs(sigma-2*n)!=2 or n==3
        count += 1
    print("Small signed offsets checked", count)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable Python assertions")
    height_constants()
    bounds()
    every_small_q()
    anchor()
    collisions()
