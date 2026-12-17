"""Rational upper bounds for the expected numbers of repairs, Python >= 3.10."""
from fractions import Fraction as Q
from math import factorial

def upper_exp_minus(x):
    # Round down x, use (1+x/2^18)^2^18 <= exp(x), and round
    # its reciprocal up at every squaring. All integers throughout.
    assert x >= 0
    D = 10**60
    t = x.numerator*D // (x.denominator * (2**18))
    u = (D*D + D+t-1)//(D+t)
    for _ in range(18):
        u = (u*u + D-1)//D
    return Q(u, D)

def estimate(n):
    N = 2**(n-1)
    small = n < 18
    m = (13*N)//8 if small else (17*N)//20
    total = Q(m,N)
    for h in range(1,(n-1)//2 + 1):
        for r in range(int(small),n-h+1):
            p = n-h-r
            beta = Q(4,3)**r * Q(23,16)**p * Q(24,23)**max(p-r,0)
            x = m * beta / N
            if small:
                a = Q(2,3)**r
                t = 2**r
                l = 2**(p+r)
                assert a*t <= beta <= l*a
                x += t * sum(a**j/j for j in range(2,7))
                if p:
                    x += (beta - t*a)**2/(2*(l-t))
            total += Q(factorial(n), factorial(h)*factorial(r)*2**r)*upper_exp_minus(x)
    return total

def main():
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    from math import comb
    J = [sum(comb(k,i)*(Q(2,2*i+1)-Q(1,2*i+2)) for i in range(k+1)) for k in range(3)]
    assert J == [Q(3,2),Q(23,12),Q(77,30)]
    assert J[2] >= Q(4,3)*J[1]
    print("Moment values:", ", ".join(map(str,J)))
    for n in range(3,30):
        x = estimate(n)
        bound = (10**6*x.numerator + x.denominator-1)//x.denominator
        limit = next(b for d,b in [(6,1850000), (7,1971000), (9,1890000),
                                   (17,1720000), (19,900000), (29,860000)] if n<=d)
        assert bound < limit
        N = 2**(n-1)
        assert int(N*x) <= Q(63,32)*N
        print(f"d={n:2}   expected pairs / 2^(d-1) <= {bound}/1000000")
    for n in (30,31):
        assert factorial(n)*upper_exp_minus(83) < Q(1,25)
        assert Q(84,100)*Q(4,3)**(n//2+1) > 83
        assert 17*2**(n-1)//20 >= Q(84,100)*2**(n-1)
    print("Large-dimension tail at d=30,31 checked.")

if __name__ == "__main__":
    main()
