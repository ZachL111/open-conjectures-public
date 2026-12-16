"""Rational certificate for the two-level skeleton covariance bound.

Run with Python 3.10+ (standard library only). The sole analytic inputs are
T(rho)=1, rho=exp(-1-sum_{h>=2} T(rho**h)/h), and the moment identities in
the proof. All arithmetic uses integers or fractions, with rounding only in
the displayed outward bounds.
"""
from fractions import Fraction as Q
from math import factorial

N = 10                    # largest order in the tree census
M = 15                    # largest cycle length in the radius bound
K = 7                     # number of projected coordinates
a, b = Q(33831, 100000), Q(33833, 100000)


def census():
    """One record per rooted unlabelled tree, retaining equal statistics."""
    records = [[] for _ in range(N + 1)]

    def children(remaining, start, count, leaves, acc):
        if remaining == 0:
            A = tuple(int(j <= count) - acc[j] for j in range(N))
            yield A, (leaves if count else 1)
            return
        # Order children by size and then by their index within the size.
        # Reusing an index allows repeated copies of an isomorphism type.
        for size in range(start[0], remaining + 1):
            first = start[1] if size == start[0] else 0
            for idx in range(first, len(records[size])):
                A, h = records[size][idx]
                yield from children(remaining-size, (size, idx), count+1,
                                    leaves+h, tuple(x+y for x, y in zip(acc, A)))

    for n in range(1, N+1):
        records[n] = list(children(n-1, (1, 0), 0, 0, (0,)*N))
        for A, h in records[n]:
            assert sum(A) == 1 and sum(map(abs, A)) <= 2*n-1 and 1 <= h <= n
    return records


trees = census()
sizes = range(1, N+1)
t = [len(level) for level in trees]
assert t == [0, 1, 1, 2, 4, 9, 20, 48, 115, 286, 719]


def lower_T(x, m):
    return sum(t[n]*x**(m*n) for n in sizes)


def upper_T(x, m):
    # Valid when rho <= x, since sum_{n>N} t_n rho^n <= T(rho) = 1.
    return lower_T(x, m) + x**((m-1)*(N+1))


def check_radius():
    # If rho <= a then 1 = rho exp(F(rho)) <= a exp(upper).
    # If rho >= b then 1 = rho exp(F(rho)) >= b exp(lower).
    # Here T(rho^h) <= rho^(h-1). The omitted exponential series is
    # bounded by its first term times a geometric majorant.
    upper = (1 + sum(upper_T(a, h)/h for h in range(2, M+1))
             + a**M/((M+1)*(1-a)))
    lower = 1 + sum(lower_T(b, h)/h for h in range(2, M+1))
    def partial(x):
        return sum(x**i/factorial(i) for i in range(16))
    assert upper < 17
    assert a*(partial(upper) + upper**16/factorial(16)/(1-upper/17)) < 1
    assert b*partial(lower) > 1


def offspring_bounds():
    # The pgf is rho*exp(sum_{h>=1} T(rho^h) z^h/h). Its logarithmic
    # derivative gives i P_i = sum_{h=1}^i T(rho^h) P_{i-h}.
    lo, hi = [a], [b]
    for i in range(1, K-1):
        lo.append((lo[i-1]+sum(lower_T(a, h)*lo[i-h] for h in range(2, i+1)))/i)
        hi.append((hi[i-1]+sum(upper_T(b, h)*hi[i-h] for h in range(2, i+1)))/i)
    p_lower = [1-sum(hi[:j]) for j in range(K)]
    return p_lower, [Q(0)] + lo


def moments():
    def c(r):
        return r*r/(1-r)
    def d(r):
        return r*r*(2-r)/(1-r)**2
    # A tree with vector A occurs in h-cycles with Poisson mean rho^(nh)/h.
    # Thus c sums rho^(nh), while d sums h*rho^(nh), over h >= 2.
    C = Q(0)    # lower bound on sum c
    H = a       # lower bound on mean number of leaves
    V = Q(0)    # upper bound on sum d ||A||^2
    J = Q(0)    # upper bound on sum c * sum_{j>=4} |A_j|
    W = [Q(0)]*N
    for n in sizes:
        cl, cu, du = c(a**n), c(b**n), d(b**n)
        C += t[n]*cl
        H += cl*sum(h for A, h in trees[n])
        V += du*sum(x*x for A, h in trees[n] for x in A)
        J += cu*sum(abs(x) for A, h in trees[n] for x in A[3:])
        for j in range(n):
            s = sum(A[j] for A, h in trees[n])
            # Bound absolute value of the entire order-n contribution.
            W[j] += cu*abs(s)

    # For n>N, c(rho^n)/rho^n <= b^n/(1-b^n) and
    # d(rho^n)/rho^n <= 2 b^n/(1-b^n)^2. Both bounds remain
    # decreasing after multiplication by n or n^2.
    n = N+1
    assert b*(n+1)**2 < n**2
    mass = 1-sum(t[j]*a**j for j in sizes)
    assert 0 < mass < 1
    tail = mass * 2*n*b**n/(1-b**n)  # ||A||_1 <= 2n
    V += mass * 4*n*n*2*b**n/(1-b**n)**2
    J += tail
    # ||w||^2 <= ||W||^2 + 2 ||W||_infty tail + tail^2.
    w2 = sum(x*x for x in W) + 2*max(W)*tail + tail**2

    # The cross term from a cycle of length h>=2 sees every coordinate
    # j<=3 in the enlarged root. Since sum A_j=1, the scalar product with
    # the enlarged root is at least 1 - sum_{j>=4} |A_j|.
    U2 = 2-C+w2+V+2*J
    p, g = offspring_bounds()
    mu = [p[j]-W[j]-tail for j in range(K)]
    assert min(mu) > 0 and min(g) >= 0 and sum(g) <= 1
    # For the tail use -3u^2/2-2ug <= 2g^2/3 and ||g||_1 = 1.
    R = (2*U2 - Q(3, 2)*sum(x*x for x in mu)
         - 2*sum(x*y for x, y in zip(mu, g))
         + Q(2, 3)*(1-sum(g))**2)
    return C, H, V, J, w2, U2, mu, g, R


def out(x, upper=True):
    scale = 10**8
    s = -1 if upper else 1
    integer = s*((s*x*scale)//1)
    return f"{integer//scale}.{integer%scale:08d}"


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so assertions are enabled.")
    check_radius()
    C, H, V, J, w2, U2, mu, g, R = moments()
    print("tree counts", t[1:])
    print("rho in (0.33831, 0.33833)")
    print("C >=", out(C, False), "V <=", out(V), "J <=", out(J))
    print("squared mean decoration norm <=", out(w2))
    print("E||U||^2 <=", out(U2))
    print("v lower", " ".join(out(x,False) for x in mu))
    print("g lower ", " ".join(out(x,False) for x in g))
    print("residual trace <=", out(R))
    print("4 E H >=", out(4*H, False))
    print("trace / (4 E H) <=", out(R/(4*H)))
    assert R < 4*H
