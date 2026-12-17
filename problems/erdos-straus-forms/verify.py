"""Exercise the batch algorithm against separate finite checks."""
from math import gcd, isqrt


def forms(m, d, limit):
    """Yield (e,h) with h^2 = -m*d mod e. Repetitions are harmless."""
    D = m*d
    for A in range(1, isqrt((4*D)//3)+1):
        for B in range(-(A//2), A//2+1):
            C, rem = divmod(D+B*B, A)
            if rem or C < A:
                continue
            R, S = isqrt(2*limit//A), isqrt(2*limit//C)
            for a in range(-R, R+1):
                for b in range(-S, S+1):
                    e = A*a*a + 2*B*a*b + C*b*b
                    if not (2 <= e <= limit) or gcd(a, b) != 1 or gcd(e, D) != 1:
                        continue
                    if b:
                        s = pow(a, -1, abs(b))
                        r = (a*s-1)//b
                    else:
                        r, s = 0, a
                    assert a*s-b*r == 1
                    h = ((A*a+B*b)*r + (B*a+C*b)*s) % e
                    assert (h*h+D) % e == 0
                    yield e, h


def type_one(m, N):
    U = isqrt(N)
    for u in range(1, U+1):
        for e in range(1, isqrt(m*u*N+1)+1):
            if gcd(m*u, e) != 1:
                continue
            d0 = e - pow(m*u*u, -1, e)
            for d in range(d0, N//u+1, e):
                if e*e <= m*u*u*d+1:
                    yield u, d, e
    for d in range(1, N//(U+1)+1):
        L = N//d
        for u in range(U+1, L+1):
            yield u, d, 1
        for e, h in forms(m, d, isqrt(m*d*L*L+1)):
            u0 = h * pow(m*d, -1, e) % e
            for u in range(U+1+(u0-U-1) % e, L+1, e):
                if e*e <= m*u*u*d+1:
                    yield u, d, e


def type_two(N):
    for u in range(1, isqrt(N)+1):
        for a in range(1, (N//u)+u+1):
            for e in range((2*u+a-1)//a, (N//u+u)//a+1):
                yield u, a*e-u, e


def direct_one(m, N):
    # Diagnostic only. The actual algorithm never trial-divides this way.
    for d in range(1, N+1):
        for u in range(1, N//d+1):
            t = m*u*u*d+1
            for e in range(1, isqrt(t)+1):
                if t % e == 0:
                    yield u, d, e


def direct_two(N):
    for u in range(1, isqrt(N)+1):
        for v in range(u, N//u+1):
            for e in range(1, u+v+1):
                if (u+v) % e == 0:
                    yield u, v, e


def direct_fractions(m, p):
    # Independent ordered search x <= y <= z using exact remainders.
    kinds = set()
    for x in range(p//m+1, 3*p//m+1):
        A, B = m*x-p, p*x
        for y in range(max(x, B//A+1), 2*B//A+1):
            z, rem = divmod(B*y, A*y-B)
            if not rem:
                assert y <= z
                kinds.add(sum(i % p == 0 for i in (x,y,z)))
    return kinds


def check(m, N):
    one, two = {}, set(type_two(N))
    for triple in type_one(m, N):
        one[triple] = 1 + one.get(triple, 0)
    assert set(one) == set(direct_one(m, N))
    assert max(one.values()) <= 12
    assert two == set(direct_two(N))
    marks = {p:set() for p in range(N+1, 2*N+1)}
    def progression(q, r):
        return range(N+1+(r-N-1) % q, 2*N+1, q)
    for u, d, t in one:
        for f in (t, (m*u*u*d+1)//t):
            for p in progression(m*u*d, -f):
                marks[p].add(1)
    for u, v, e in two:
        for p in progression(m*u*v, -e):
            marks[p].add(2)
    primes = [p for p in marks if all(p % i for i in range(2, isqrt(p)+1))]
    for p in primes:
        assert marks[p] == direct_fractions(m, p)
    print(m, N, len(one), len(two), max(one.values()), len(primes),
          sum(not marks[p] for p in primes))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Keep assertions enabled')
    print('m N type-I-triples type-II-triples max-repeats primes unmarked')
    for m in (4, 5, 6, 11, 23):
        for N in (29, 64, 103, 256, 511):
            check(m, N)
