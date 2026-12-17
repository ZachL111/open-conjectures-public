"""Sanity checks with exact rational arithmetic. No floating-point thresholds."""
from fractions import Fraction as F

def exit_table(n, p):
    """Solve the absorbing recurrence by forward elimination, then substitution."""
    up, rhs = [F(0)], [F(0)]
    for i in range(1, n):
        d = 1 - (1-p)*up[-1]
        up.append(p/d)
        rhs.append((1-p)*rhs[-1]/d)
    v = [F(0)]*n + [F(1)]
    for i in reversed(range(1, n)):
        v[i] = rhs[i]+up[i]*v[i+1]
    return v

def main():
    cases = 0
    for L in range(2, 34):
        for R in (20, 24, 64):
            bias = F(2, L*R)
            eta = (1-bias)/(1+bias)
            left = exit_table(L, (1+bias)/2)
            right = exit_table(L, (1-bias)/2)
            a = (1-eta)/(1-eta**L)
            assert left[1] == a and right[1] == a*eta**(L-1)
            assert F(1,L) <= a <= F(2,L)
            r = a/(2*right[1])
            assert r <= F(2,3)
            assert a/(a+2*right[1]+F(1,L)) >= F(1,4)
            assert F(1,L)/(a+2*right[1]+F(1,L)) >= F(1,7)
            block = exit_table(R, 1/(1+r))
            assert 1-block[R-1] == (1-r)*r**(R-1)/(1-r**R)
            assert 1-block[R-1] >= r**R/2
            if L >= 5:
                assert (2*r)**R/8 > 3  # 4(1-1/5) > ln(24)
            cases += 1
    print("exact corridor and crossing recurrences:", cases, "passed")
    print("short examples use smaller lengths than the asymptotic construction")
    for R in (20,24,32,48,64,80):
        L = R*R
        r = ((R*L+2)**(L-1))
        q = ((R*L-2)**(L-1))
        assert 3*r <= 4*q and r**R > 24*q**R
        print("R =", R, "h =", L, "block amplification exceeds 3")
    print("These checks do not certify the expander theorem or the analytic proof.")

if __name__ == "__main__":
    main()
