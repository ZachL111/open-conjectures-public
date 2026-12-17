"""Integer enclosures for two threshold calculations. Run with Python 3.10+."""
from math import factorial
from functools import lru_cache

if not __debug__:
    raise RuntimeError("Assertions must be enabled.")
S = 1 << 64
N = 48
assert 2*6**(N+1)*S < factorial(N+1)


class Box:
    __slots__ = ('lo','hi')
    def __init__(self, lo, hi):
        assert lo <= hi
        self.lo, self.hi = lo, hi
    def __neg__(self):
        return Box(-self.hi, -self.lo)
    def __add__(self, other):
        if isinstance(other, int):
            return Box(self.lo + S*other, self.hi + S*other)
        return Box(self.lo + other.lo, self.hi + other.hi)
    __radd__ = __add__
    def __sub__(self, other):
        return self + (-other)
    def __rsub__(self, other):
        return -self + other
    def __mul__(self, other):
        if isinstance(other, int):
            if other < 0:
                return (-self) * (-other)
            return Box(self.lo*other, self.hi*other)
        t = (self.lo*other.lo, self.lo*other.hi, self.hi*other.lo, self.hi*other.hi)
        return Box(min(t)//S, -((-max(t))//S))
    __rmul__ = __mul__
    def __truediv__(self, other):
        assert other.lo > 0
        return self * Box(S*S//other.hi, -((-S*S)//other.lo))
    def positive(self):
        return self.lo > 0
    def excludes_zero(self):
        return self.lo > 0 or self.hi < 0


@lru_cache(maxsize=16384)
def endpoint(x, j):
    # Approximate S times E_j(x/S), with absolute error below 512 units.
    assert abs(x) <= 6*S and 0 <= j <= 4
    value = S
    for i in range(N, 0, -1):
        value = S + (x*value)//(S*(i+j))
    return value//factorial(j)


def phi(x, j):
    # E_j and E_j' are both increasing. E_j'=E_j-j E_(j+1).
    return Box(endpoint(x.lo,j)-512, endpoint(x.hi,j)+512)


class Jet:
    __slots__ = ('v','d')
    def __init__(self, v, d):
        self.v, self.d = v, d
    def __neg__(self):
        return Jet(-self.v, -self.d)
    def __add__(self, other):
        if isinstance(other, int):
            return Jet(self.v + other, self.d)
        return Jet(self.v + other.v, self.d + other.d)
    __radd__ = __add__
    def __sub__(self, other):
        return self + (-other)
    def __rsub__(self, other):
        return -self + other
    def __mul__(self, other):
        if isinstance(other, int):
            return Jet(self.v*other, self.d*other)
        return Jet(self.v*other.v, self.v*other.d + self.d*other.v)
    __rmul__ = __mul__
    def __truediv__(self, other):
        r = self.v / other.v
        return Jet(r, (self.d - r*other.d)/other.v)


def E(x, j):
    y = phi(x.v, j)
    if j == 0:
        dy = y
    else:
        # Evaluate at endpoints before subtracting to avoid dependency loss.
        a,b = x.v.lo,x.v.hi
        dy = Box(endpoint(a,j)-j*endpoint(a,j+1)-512*(1+j),
                 endpoint(b,j)-j*endpoint(b,j+1)+512*(1+j))
    return Jet(y, x.d*dy)


def check(tbox, ybox, large):
    if (tbox*phi(-tbox,2)-ybox).positive():
        return True
    t = Jet(tbox, tbox)
    y = Jet(ybox, ybox*(phi(-tbox,1)/phi(-tbox,2) - 1))
    a = t*y
    b = t*(1-y)
    G = E(t,1)
    x = y/G
    if large:
        B = t*E(t,2)/G
        W = (1-E(-t,0))*E(b,0)
        f = t-W-B*a*E(x,2)
        g = t+B*b-2*W/(1+E(-a,0))
    else:
        H = E(t,2)
        f = y*E(-a,1) - H/G*E(x,1)
        g = y*(y*E(a,2)*(1+t*H*(2-y))+H*(2-y)-2*E(t,3))-2*H*H
    return ((f.v.excludes_zero() or f.d.positive()) and
            (g.v.excludes_zero() or g.d.positive()))


def cover(left, right, large):
    todo = [(left*S, right*S, 0, S, 0)]
    leaves = depth = 0
    while todo:
        a,b,c,d,h = todo.pop()
        if check(Box(a,b), Box(c,d), large):
            leaves += 1
            depth = max(h, depth)
            continue
        assert h < 50, (a/S,b/S,c/S,d/S)
        if b-a >= (right-left)*(d-c):
            mid = (a+b)//2
            todo.extend([(a,mid,c,d,h+1),(mid,b,c,d,h+1)])
        else:
            mid = (c+d)//2
            todo.extend([(a,b,c,mid,h+1),(a,b,mid,d,h+1)])
    print(f'{left} <= t <= {right}: {leaves} boxes, maximum depth {depth}')
    return leaves


def rat(n, d=1):
    return Box(n*S//d, -((-n*S)//d))


def example():
    # Direct evaluation at m=13/10, independent of the differentiated tests.
    for i,n,lo in ((1,39332144984,30160193), (2,39100818238,30595879),
                   (0,38656159066,31432539)):
        for j in (n, n+1):
            t = rat(j, 10**11)
            u = phi(-t,0)
            z = 1-u
            lam = 1-(t/z-1)*10/rat(3)
            assert (lam-rat(lo,10**8)).positive()
            assert (rat(lo+1,10**8)-lam).positive()
            mu = rat(13,10)*(1-lam)
            q = phi(-mu*z,0)
            g = mu*u/(1-lam*u)
            signs = [phi(-mu,0) - q*(1-g)/(1-q*g),
                     1-rat(13,10)*g,
                     g*(mu+lam+lam/(1-lam*u))*u/(q*(1-lam*u))-2*g*(1-g)/(1-q)]
            assert (signs[i]*(1 if j>n else -1)).positive()
        print(f'm=1.3: 0.{lo} < lambda_{i} < 0.{lo+1}')


if __name__ == '__main__':
    count = cover(0,1,False)+cover(1,6,True)
    print(count, 'terminal boxes, both upward-crossing tests certified')
    example()
