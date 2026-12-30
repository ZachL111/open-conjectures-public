"""Reproducible finite checks. Run with Python 3.10+ without -O."""
from collections import Counter
from fractions import Fraction as F
from itertools import product, combinations
from math import asin, erf, exp, gcd, log, pi, prod, sqrt
from random import Random
if not __debug__:
    raise SystemExit("Enable assertions.")


def factor(n):
    p = 2
    while p * p <= n:
        if n % p == 0:
            v = 0
            while n % p == 0:
                n //= p
                v += 1
            yield p, v
        p += 1
    if n > 1:
        yield n, 1


def conductor(q, subset):
    # Compare two exact formulas, coefficient of log(p) at a time.
    count = 0
    total = 0.
    for p, nu in factor(q):
        t = q // (p ** nu)
        mods = [q // (p**j) for j in range(1, nu + 1)]
        sizes = [p ** j for j in range(1, nu)] + [(p-1) * p**(nu-1)]
        assert sum(F(1, m) for m in sizes) == F(1, p-1)
        mult = Counter(a % t for a in subset)
        for a in subset:
            m = mult[a % t]
            total += log(m)
            degree = F()
            for b in subset:
                d = q // gcd(q, a-b)
                w = sum((F(1, s) for mod, s in zip(mods, sizes)
                         if (a-b) % mod == 0), F()) - F(int(a == b), p-1)
                direct = F(p, d*(p-1)) if d > 1 and p**nu % d == 0 else F()
                assert w == direct
                degree += w
                count += 1
            assert float(degree)*log(p) <= log(m)+1.e-12
    assert total <= len(subset)*log(len(subset))+1.e-10
    return count


def boxes():
    q = 2**100 * 9 * 5
    primes = (7, 11, 13)
    h = 4
    binary = (3, 5)
    # Choose a nonidentity unit in each reduction kernel.
    units = [next(1+k*(q//p) for k in range(1,p)
                  if gcd(1+k*(q//p), q) == 1) for p in binary]
    points = {}
    for c in product(*([range(h)]*3 + [range(2)]*2)):
        x = prod(t**e for t, e in zip(primes+tuple(units), c)) % q
        assert x not in points and gcd(x, q) == 1
        points[x] = c
    n = len(points)
    assert sum((-1)**sum(c) for c in points.values()) == 0
    K, W = set(), set()
    total = 0.
    for x, c in points.items():
        for j, p in enumerate(primes):
            if p*x % q in points:
                d = points[p*x % q]
                assert all(b-a == (i == j) for i,(a,b) in enumerate(zip(c,d)))
                K.add((x,p))
                total += 2*log(p)/p
    for x, y in combinations(points,2):
        d = q // gcd(q, x-y)
        if 1 < d <= n**3 and len(list(factor(d))) == 1:
            assert d in binary
            i = len(primes) + binary.index(d)
            assert [j for j,(a,b) in enumerate(zip(points[x],points[y])) if a != b] == [i]
            W.add((x,y))
            total += 2*log(d)/(d-1)
    assert len(K) == n*(h-1)*len(primes)//h and len(W) == n*len(binary)//2
    predicted = (2*(1-1/h)*sum(log(p)/p for p in primes)
                 + sum(log(p)/(p-1) for p in binary))
    assert abs(total/n-predicted) < 1.e-12
    print(f"Mixed box: {n} vertices, {len(K)} ordinary and {len(W)} conductor edges.")
    print(f"Mean degree: {predicted:.10f}.")
    for j in range(1,10):
        m, q = 2**j, 2**50
        counts = Counter(q//gcd(q,i*(q//m)) for i in range(1,m))
        assert counts == Counter({2**i:2**(i-1) for i in range(1,j+1)})
        assert sum(F(2*c,d) for d,c in counts.items()) == j
    print("Binary fibers: 9 exact degree identities.")


def simpson(f, left, right, N):
    assert N % 2 == 0
    h = (right-left)/N
    return h/3*(f(left)+f(right)+sum((2+2*(i%2))*f(left+h*i) for i in range(1,N)))


def gaussian():
    # Only R_12=r differs from independence. Integrate the cone
    # likelihood over X2=t, X1>t, X3<t and compare with the exact
    # quadrant probability for (X1-X2, X2-X3).
    phi = lambda t: exp(-t*t/2)/sqrt(2*pi)
    Phi = lambda t: (1+erf(t/sqrt(2)))/2
    worst = 0.
    for r in [-.88,-.7,-.2,0.,.25,.65,.92]:
        s = sqrt(1-r*r)
        integrand = lambda t: phi(t)*Phi((r-1)*t/s)*Phi(t)
        prob = simpson(integrand, -11, 11, 10000)
        exact = .25 - asin(sqrt(1-r)/2)/(2*pi)
        worst = max(worst,abs(prob-exact))
        # Direct check of likelihood formula at a grid of points.
        for i,j in product(range(-6,7),repeat=2):
            x,y = i/3,j/3
            original = phi(x)*phi((y-r*x)/s)/s
            exponent = (2*r*x*y-r*r*(x*x+y*y))/(2*s*s)
            assert abs(original-phi(x)*phi(y)*exp(exponent)/s)<1e-13
    assert worst < 2.e-12
    print("Gaussian likelihood: 1183 values, 7 cone probabilities, errors below 2e-12.")


def main():
    rng = Random(31807)
    checked = samples = 0
    for q in list(range(3,62))+[64,72,80,81,90,96,105,120,125,180,210,225,240,360]:
        U = [a for a in range(1,q) if gcd(a,q)==1]
        sets = [U] + [rng.sample(U,rng.randint(1,min(18,len(U)))) for _ in range(6)]
        for A in sets:
            checked += conductor(q,A)
            samples += 1
    print(f"Conductor: {checked} exact coefficients on {samples} ordered samples.")
    print("Local row bound and entropy bound passed on all samples.")
    boxes()
    gaussian()
    print("PASS. These checks do not verify the asymptotic theorems or hypotheses.")


if __name__ == "__main__":
    main()
