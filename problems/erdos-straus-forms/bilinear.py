"""Checks for the second algorithm. Use direct form loops, not fast box reporting."""
from math import isqrt
from fractions import Fraction


def floor_sum(n, a, b, c):
    """Sum floor((a*i+b)/c), i=0,...,n-1."""
    qa, a = divmod(a, c)
    qb, b = divmod(b, c)
    main = qa*n*(n-1)//2 + qb*n
    if not n:
        return main
    h = (a*(n-1)+b)//c
    if h == 0:
        return main
    return main + h*n - floor_sum(h, c, c-b+a-1, a)


def reduced(disc):
    for A in range(1, isqrt(4*disc//3)+1):
        for B in range(-(A//2), A//2+1):
            C, rem = divmod(disc+B*B, A)
            if C >= A and rem == 0:
                yield A,B,C


def power_box(x):
    y = Fraction(1)
    while 4*y <= 3*x:
        y *= Fraction(4,3)
    return y


def check(m, N):
    U = max(u for u in range(1,N) if u**5 <= N*N)
    found, expected = set(), set()
    tests = 0
    for d in range(1, N//(U+1)+1):
        Y = 1 << (d.bit_length()-1)
        if Y <= U:
            continue
        D = m*d
        L = N//d
        max_e = isqrt(D*L*L+1)
        for u in range(U+1, L+1):
            for e in range(Y+1, isqrt(D*u*u+1)+1):
                if (D*u*u+1) % e == 0:
                    expected.add((u,d,e))
        for A,B,C in reduced(D):
            R,S = power_box(A), power_box(C)
            assert R <= S and Y <= R*S <= 3*m*Y and 3*abs(B)<=2*R
            def vectors(bound):
                i_max = isqrt(2*bound//A)
                j_max = isqrt(2*bound//C)
                for i in range(-i_max, i_max+1):
                    for j in range(-j_max, j_max+1):
                        v = A*i*i+2*B*i*j+C*j*j
                        if 0 < v <= bound:
                            yield i,j,v
            for a,b,e in vectors(max_e):
                if e <= Y:
                    continue
                E = 1 << (e.bit_length()-1)
                F = Fraction((m+1)*N*N, Y*E)
                assert E>=Y and E<=F and R*a*a<=6*E and S*b*b<=6*E
                for i,j,f in vectors(int(F)):
                    tests += 1
                    if A*a*i+B*(a*j+b*i)+C*b*j != 1:
                        continue
                    u = b*i-a*j
                    assert R*i*i<=3*F and S*j*j<=3*F
                    assert e*f == D*u*u+1
                    if U < u <= L and e <= f:
                        found.add((u,d,e))
    assert expected and expected == found
    print(m,N,tests,len(found))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Keep assertions enabled')
    count = 0
    for n in range(12):
        for a in range(-11,12):
            for b in range(-11,12):
                for c in range(1,16):
                    assert floor_sum(n,a,b,c)==sum((a*i+b)//c for i in range(n))
                    count += 1
    print('Signed floor sums checked:', count)
    print('m N vector-pairs distinct-middle-triples')
    for m in (4,5,11):
        for N in (24,64,128,256):
            check(m,N)
