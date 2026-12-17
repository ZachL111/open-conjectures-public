"""Exact finite checks for the singular shifts. Python 3.10+, standard library."""
from math import comb, isqrt
from fractions import Fraction

ROWS = ((1,-1,1), (1,1,2), (2,-1,2), (2,1,4))
LABELS = ("m-1", "m+1", "2m-1", "2m+1")


def prime(p):
    return p >= 2 and all(p % j for j in range(2, isqrt(p)+1))


def wilson(p):
    w = 1
    for j in range(1, p):
        w = (w*j) % (p*p)
    assert (w+1) % p == 0
    return (w+1)//p % p


def diagnostics(p, row, W, Q):
    s, d, c = ROWS[row]
    # m = a*p+r, 1 <= r < p. Choose a making B divisible by p^2.
    r = (-d * pow(s,-1,p)) % p
    a = ((2-r)*pow(p-1,-1,p*p)) % (p*p)
    assert ((p-1)*a+r-2) % (p*p) == 0
    assert s*((p-1)*a+r-2) == (p-1)*((s*(a*p+r)+d)//p)-c

    def q(x):
        return (pow(x,p-1,p**3)-1)//p

    def whole(t):
        f = [q(j+t*p) for j in range(1,p)]
        return sum(f), sum(x*x for x in f)

    def partial(t):
        f = [q(j+t*p) for j in range(1,r)]
        return sum(f)-q(r+t*p), sum(x*x for x in f)-q(r+t*p)**2

    # Both block sums have degree at most two in t modulo the
    # respective moduli. Sum the Newton interpolants for t=0,...,a-1.
    f0, g0 = whole(0)
    f1, g1 = whole(1)
    f2, g2 = whole(2)
    ft, gt = partial(a)
    D = (ft+a*f0+comb(a,2)*(f1-f0)+comb(a,3)*(f2-2*f1+f0)) % (p*p)
    G = (gt+a*g0+comb(a,2)*(g1-g0)+comb(a,3)*(g2-2*g1+g0)) % p
    assert f0 % p == W and q(2) % p == Q
    assert D % p == (-(W+1), -2*(W-2), -(W+Q+2), -2*(W+Q-4))[row] % p
    if p <= 41:
        m = a*p+r
        assert D == (sum(q(j) for j in range(1,m) if j % p)-q(m)) % (p*p)
        assert G == (sum(q(j)**2 for j in range(1,m) if j % p)-q(m)**2) % p
    if D % p == 0:
        H = G*pow(2,-1,p) % p
        L = (D//p-H) % p
        assert H and L
        return p, LABELS[row], W, Q, D//p, G, H, L


def check_small():
    # Independently test the quadratic formula and the p-adic valuation
    # prediction directly with modular exponentiation on the unit terms.
    tests = 0
    for p, row, H, L in ((5,2,3,3), (19,1,8,8), (41,2,8,7)):
        s,d,_ = ROWS[row]
        r = (-d*pow(s,-1,p)) % p
        a = ((2-r)*pow(p-1,-1,p*p)) % (p*p)
        for i in range(2):
            m = (a+i*p*p)*p+r
            B = (p-1)*(m//p)+r-2
            for t in (1, 2, p, 2*p, p*p):
                b = int(t % p == 0)+int(t % (p*p) == 0)
                n = (p-1)*t
                modulus = p**(b+3)
                F = (sum(pow(j,n,modulus) for j in range(1,m) if j % p)
                     -pow(m,n,modulus)) % modulus
                assert (F-B-p*p*t*(L+H*t)) % modulus == 0
                if b:
                    assert (F-B) % p**(b+2) == 0 and (F-B) % modulus != 0
                tests += 1
    return tests


def coefficients(p,j):
    # The Newton check above uses direct evaluations. Here, for all
    # residues, use coefficients of powers t^0, t^1, t^2 instead.
    q = (pow(j,p-1,p**3)-1)//p
    c = (p-1)*pow(j,p-2,p*p) % (p*p)
    v = p*comb(p-1,2)*pow(j,p-3,p) % (p*p)
    return q,c,v,q*q%p,2*q*c%p,c*c%p


def singular(p):
    cs = [coefficients(p,j) for j in range(1,p)]
    U0,U1,U2,V0,V1,V2 = map(sum,zip(*cs))
    A0=A1=A2=B0=B1=B2=0
    for r,(q,c,v,u,e,f) in enumerate(cs,1):
        a = (r-2)*(1+p) % (p*p)
        t = a*(a-1)//2
        z = a*(a-1)*(2*a-1)//6
        D = (a*U0+t*U1+z*U2+A0-q+a*(A1-c)+a*a*(A2-v)) % (p*p)
        if D % p == 0:
            G = (a*V0+t*V1+z*V2+B0-u+a*(B1-e)+a*a*(B2-f)) % p
            H = G*((p+1)//2) % p
            L = (D//p-H) % p
            yield r,D//p,G,H,L
        A0+=q
        A1+=c
        A2+=v
        B0+=u
        B1+=e
        B2+=f


def main():
    found = []
    total = count = hits = 0
    ratio = Fraction(1)
    exceptions = []
    for p in range(5,5001):
        if not prime(p):
            continue
        count += 1
        total += p-1
        data = list(singular(p))
        if data:
            hits += 1
        ratio *= Fraction(p-len(data),p)
        for r,D,G,H,L in data:
            assert L
            exceptions.append((p,r,D,G,H,L))
        W = wilson(p)
        Q = (pow(2,p-1,p*p)-1)//p
        for row,(s,d,c) in enumerate(ROWS):
            r = (-d*pow(s,-1,p)) % p
            entry = next((x for x in data if x[0] == r),None)
            assert bool(entry) == ((W+1,W-2,W+Q+2,W+Q-4)[row] % p == 0)
            if entry or p <= 101:
                result = diagnostics(p,row,W,Q)
                if result:
                    assert entry and entry[1:] == result[4:]
                    found.append(result)
    print("primes from 5 to 5000:", count)
    print("unit residues:",total)
    print("singular residues:",len(exceptions),"at",hits,"primes")
    print("singular residues with L = 0:",sum(x[-1]==0 for x in exceptions))
    print("singular residues with H = 0:",[x[:2] for x in exceptions if x[-2]==0])
    print("density ratio times 1000000, rounded down:",ratio*1000000//1)
    print("p shift W Q D/p G H L")
    for record in found:
        print(*record)
    assert len(found) == 6
    print("direct unit-sum checks:", check_small())
    print("singular list in increasing order")
    print("p r D/p G H L")
    for record in exceptions:
        print(*record)


if __name__ == "__main__":
    main()
