"""Integer certificates and range checks for the diameter-minimum paper."""
from math import isqrt

SCALE = 10**14


# A short interval type is sufficient because all expressions are linear
# combinations of radicals with rational coefficients of denominator <= 4.
class Bound:
    def __init__(self, lo, hi):
        self.lo, self.hi = lo, hi

    def __add__(self, other):
        return Bound(self.lo + other.lo, self.hi + other.hi)

    def __neg__(self):
        return Bound(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-other)

    def __rmul__(self, k):
        assert k >= 0 and isinstance(k, int)
        return Bound(k * self.lo, k * self.hi)

    def between(self, lo, hi):
        # lo and hi are given in millionths.
        assert lo * SCALE < 10**6 * self.lo <= 10**6 * self.hi < hi * SCALE

    def positive(self):
        assert self.lo > 0

    def __repr__(self):
        return f'[{self.lo},{self.hi}]/{SCALE}'


def f(x, y):
    z = isqrt((x*x + x*y + y*y)*SCALE**2)
    return Bound(z, z + 1)


c = f(2, 2)


def g(d):
    return f(d, 2) - c


def P(d):
    return d*g(d) + (d-2)*g(1)


def W(d, e):
    return g(d) + g(e) + c - f(d, e)


L = W(3, 3)
D = P(3) - L
G = c - 2*g(1)
Q = f(3, 1) - f(3, 2) - g(1)
delta = P(4) - 3*D - L - 4*(W(4, 3)-L)
Z = 2*f(4, 3) - f(3, 3) - f(4, 4)
gain = Z - 2*delta


def constants():
    for name, v, lower in [
        ('L', L, 57543), ('D', D, 1808497), ('G', G, 5100802),
        ('Q(3)', Q, 65002), ('delta', delta, 5891),
        ('Z', Z, 41169), ('gain', gain, 29385)
    ]:
        print(name, v)
        v.between(lower, lower+1)
    (20*f(1, 1) - 19*D).positive()
    (4*(G-L) - 11*D).positive()
    (G - 2*D - L).positive()
    (3*D + L - G).positive()
    (D-Q).positive()


def height(b, eps):
    # First j >= 0 with (3+eps)*2**j >= b+2.
    return ((b+1)//(3+eps)).bit_length()


def floor_radius(b, eps):
    return 3*height(b-1, eps) + (b+2)//2 + 3 if b >= 4 else 4


def U(b, R, eps):
    h = height(b, eps)
    if h >= R:
        return 1 + eps + (3+eps)*((1 << R)-1)
    return 1 + eps + (3+eps)*((1 << h)-1) + (b+2)*(R-h)


def V(b, R, eps):
    h = height(b-1, eps)
    def width(j):
        if eps:
            return 6 << j
        return 9 << (j-1) if j else 4
    return 1 + eps + sum(min(b, width(j)) for j in range(min(h, R))) + b*max(R-h, 0)


def table():
    for eps in (0, 1):
        nu = 3+eps
        print('epsilon', eps)
        for h in range(1, 6):
            gaps = []
            for B in range(max(5, (nu << (h-1))+1), (nu << h)+1):
                r = 4*(B+1)//19
                R = floor_radius(B-1, eps)
                assert h == height(B-2, eps) and B > 4*r
                gap = U(B-2, R, eps) - 1 - 4*r*(R+eps)
                assert gap >= 0
                gaps.append((gap, B, r))
            print(h, 'minimum gap, B, rank', min(gaps))
        first = None
        count = 0
        for b in range(4, 10001):
            h = height(b-1, eps)
            R = floor_radius(b, eps)
            difference = V(b, R, eps)-U(b-1, R, eps)
            assert 6*(difference + R-h) <= 4*b-3*nu
            assert height(b, eps) + 3 <= R
            if difference > 0:
                count += difference
                assert b >= 12 and difference <= R-h-1
                if first is None:
                    first = (b, 2*R+eps, U(b-1, R, eps)+1, difference)
        print('first (b,d,n,width)', first)
        print('number of (b,R) with exceptions up to b=10000', count)
    for h in range(6, 101):
        x = 4 << (h-1)
        b = 3*x//2
        R = x+h-3
        if R < floor_radius(b, 1):
            continue
        assert V(b, R, 1) == U(b-1, R, 1)+1 == 3*x*(x-1)//2-4
    print('sharp asymptotic family checked through h=100')


if __name__ == '__main__':
    constants()
    table()
