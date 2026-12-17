"""Rational checks of the hypercube comparison. Run with Python 3.10+."""
from fractions import Fraction as F
from itertools import permutations, product
from math import comb, factorial

def check(ok):
    if not ok:
        raise ArithmeticError("comparison failed")

def fair(d):
    """Count independent sets by all vertex subsets in dimensions 2,3,4."""
    N = 2**d
    adj = [sum(1 << (i ^ (1 << k)) for k in range(d)) for i in range(N)]
    A = [0] * (N//2 + 1)
    for mask in range(1 << N):
        if all(not (mask >> i & 1 and adj[i] & mask) for i in range(N)):
            A[mask.bit_count()] += 1
    # Independent cross-check by checking all edge directions when d <= 3.
    p = 1 - sum(F(a, (-N)**j) for j, a in enumerate(A))
    if d <= 3:
        edges = [(i, j) for i in range(N) for j in range(i) if adj[i] >> j & 1]
        winning = 0
        for bits in product(range(2), repeat=len(edges)):
            losers = {edge[b] for b, edge in zip(bits, edges)}
            winning += len(losers) != N
        check(p == F(winning, 2**len(edges)))
    print(f"d={d}, independent sets {A}, fair probability {p}")
    return p

def square():
    """Directly count the square with three voters, including all first ballots."""
    winners = 0
    orders = list(permutations(range(4)))
    for ballots in product(orders, repeat=3):
        def beats(i, j):
            return sum(v[i] > v[j] for v in ballots) >= 2
        winners += any(beats(i, i^1) and beats(i, i^2) for i in range(4))
    print(f"Three-voter square, {winners} of {24**3} profiles have winners")
    check(F(winners,24**3) > F(920,1000))

def rational():
    z = F(1, 3)
    asin = z + z**3/6 + 3*z**5/40
    pi = F(22,7)
    log = F(511,1000)
    check(sum(log**j/factorial(j) for j in range(6)) > F(5,3))
    T = F(54,1000)
    G = F(1495,10000)
    check(asin/(2*pi) > T)
    check(F(1,16) + 3*asin/(4*pi) + 3*(F(1,6)-log/4)/(2*pi**2) > G)
    A = F(3,16) - 2*T
    check(1 - A > F(920,1000))
    check(A*A + 4*(F(1,4)+T)*A + 12*(F(1,8)-T/2)**2 < F(220,1000))
    def p3(t):
        return F(1,8) + 3*t/2
    def floor(t):
        return F(1,16) + 3*t/2 + t*t
    def D(t,p):
        return 8*p - F(68,3)*p*p - 8*p3(t)**2 + 16*p3(t)*(5*(p-t)/2-F(1,8))
    def first(t):
        return F(3185683,3000000)-203*t/100-78*t*t
    def second(t):
        return F(67,192)+8*t-173*t*t/6-8*t**3-68*t**4/3
    # Five exact evaluations determine polynomials of degree at most four.
    for i in range(5):
        t = F(i,50)
        check(D(t, G) == first(t))
        check(D(t, floor(t)) == second(t))
    u = F(1,12)
    check(8-F(136,15)+40*p3(T)>0)
    check(8-173*u/3-24*u*u-272*u**3/3 > 0)
    t = F(559,10000)
    check(min(first(t),second(t))>F(7044,10000))
    t = F(56,1000)
    check(F(7,5)*min(G,floor(t))>p3(t))
    check(1/(1+1/(16*G*F(10,7))+(F(96,100)*10-6)/32)>F(71,100))
    check(1/(16*G*F(10,7)**2)<F(205,1000))
    check((F(96,100)*15-7)/64<F(158,1000))
    check(F(96,100)*21/128<F(158,1000))
    check(1/(1+F(205+158,1000))>F(73,100))
    d, n = 5, 32
    bon = 1-F(n-d-1,2*n)+F((n-d-1)*(n-2*d-2)+2*comb(d,2),6*n*n)
    check(bon < F(682,1000))
    check(1-F(57,128)+F(1,6)<F(722,1000))
    print("All rational endpoint, polynomial and tail comparisons passed.")

if __name__ == "__main__":
    check(fair(2) == F(7,8))
    check(fair(3) < F(766,1000))
    check(fair(4) < F(704,1000))
    square()
    rational()
