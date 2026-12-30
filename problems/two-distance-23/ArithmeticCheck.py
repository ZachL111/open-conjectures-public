"""Rational calculations for Sections 5 to 9. Python 3.9 or newer."""
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("Enable assertions")


def f(n, s):
    return F(1, 4) + F(6, n) - (s-F(5, 2))**2


def levels(p, q, l):
    s = 2 - F(2, p) + F(2*l, p*p)
    t = (154-s)/69
    return f(p, s) + 9*f(q, t) + 3*(4-s-t) - (s+3*t)**2/22


for p in range(7, 139):
    q = max(p, 64-p)
    z = levels(p, q, 0)
    assert z == -F(58, 23) + F(266, 23*p) - F(96, 23*p*p) + F(54, q) < 0
assert levels(7, 57, 0) == -F(158, 21413)
assert levels(32, 32, 0) == -F(351, 736)
for p, lmax in zip(range(2, 7), [1, 3, 3, 3, 1]):
    for l in range(p*(p-1)//2+1):
        assert (levels(p, 64-p, l) >= 0) == (l <= lmax)
assert [levels(p, 64-p, l) for p, l in [(4, 4), (5, 4), (6, 2)]] == [
    -F(14, 115), -F(161614, 848125), -F(430, 18009)]

for b in [0, 1, 2]:
    assert 62**2*f(62, F(b, 62)) - F(b*b, 21) == -F(22*b*b, 21)+310*b-22692


def possible(n, k):
    return (252+k*(5*n-12))**2 >= 4*(k+1)*(15876+k*(6*n*n-6*n-756))


eigs = []
for n in range(62, 151, 4):
    k = min(k for k in range(1, 22) if possible(n, k))
    assert 88*(k-1) >= 19*(n-62)
    eigs.append(k)
assert eigs == [1, 3, 5, 7, 8, 10, 11, 13, 14, 15, 16, 16, 17, 17,
                18, 18, 19, 19, 19, 20, 20, 20, 20]
print("Root lattice bounds, eigenvalue cutoffs", *eigs)

counts = [75900, 97200, 22356, 1104]
for k, v in enumerate([1, 1, F(3*24, 26), F(15*24**2, 26*28)]):
    assert sum(n*i**(2*k) for i, n in enumerate(counts)) == 196560*v
for norm, m in [(4, [112, 2, 0]), (6, [162, 0, 2]), (6, [132, 12, 0])]:
    assert sum(n*(i+1)**2 for i, n in enumerate(m)) == 30*norm
    assert sum(n*(i+1)**4 for i, n in enumerate(m)) == 9*norm**2


def p_bound(n, goal):
    """Check that the lower bound on p(1-p) exceeds goal."""
    k = 277-n
    rad = (F(6, k)-F(1, 96))*(F(6, n)-F(1, 96))
    assert rad == (1+F(299*576, n*k))/96**2
    gap = F(25, 96)-goal
    assert gap > 0 and gap**2 > rad


def r_bound(k, goal):
    """Check that the upper bound on r is below goal."""
    assert goal > F(101, 48)
    assert F(24, 23)*(goal-F(101, 48))**2 > F(6, k)-F(1, 96)


for n in range(185, 261):
    p_bound(n, F(19, 100))
    assert F(19, 100) > F(33, n)
for n in range(93, 185):
    k = 277-n
    p = F(17, 50)
    p_bound(n, p*(1-p))
    t = F(7, 3) if n >= 100 else F(113, 50)
    r_bound(k, t)
    assert n*p*p > 6*t-3+F(9, k)
for n in range(73, 93):
    p_bound(n, F(2, 9))
p0, p1 = F(343, 1000), F(345, 1000)
p_bound(89, p0*(1-p0))
r_bound(188, F(9, 4))
assert 89*p0**2 > 6*F(223, 100)-3+F(9, 188)
assert 89*p1**2 > 6*F(9, 4)-3+F(9, 188)
gap = F(5, 46)*(F(9, 2)-F(9, 4))-F(229, 1000)
rad = F(276-89, 46*89)*(F(6, 188)-F(1, 96)
                         - F(24, 23)*(F(223, 100)-F(101, 48))**2)
assert gap > 0 and gap**2 > rad and F(229, 1000) > p1*(1-p1)
print("Frame counts and two-sphere cutoffs verified")

for t in range(5):  # identities of degree at most four
    r = F(21, 2)+t
    a = ((r-F(7, 2))/2)**2
    assert (3*(a-F(1, 4))*(a-F(9, 4))-(9*r*r-75*r+F(621, 4))
            == F(3*t**4, 16)+F(21*t**3, 4)+F(177*t*t, 4)+117*t)
print("Large-radius inequality verified")
