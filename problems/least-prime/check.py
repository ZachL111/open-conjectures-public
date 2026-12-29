"""Rational certificates for the test functions, using only Python's stdlib."""
from fractions import Fraction as Q
from math import factorial, isqrt

if not __debug__:
    raise RuntimeError("Run without -O")


def exp_minus(z):
    # Alternating bounds for exp(-z), 0 <= z <= 1.
    assert 0 <= z <= 1
    lo = sum((-z)**i / factorial(i) for i in range(20))
    return lo, lo + z**20 / factorial(20)


def sqrt_bounds(t):
    scale = 10**10
    i = isqrt(t.numerator * scale**2 // t.denominator)
    assert Q(i, scale)**2 <= t < Q(i + 1, scale)**2
    return Q(i, scale), Q(i + 1, scale)


# Linear polynomials in v=exp(-2c) represented by a pair (constant, slope).
def lincomb(terms):
    terms = list(terms)
    return tuple(sum(f * pair[j] for f, pair in terms) for j in (0, 1))


def enclosure(pair, v):
    b, a = pair
    vals = [b + a * x for x in v]
    return min(vals), max(vals)


c = Q(7, 25)
B = Q(16, 5)
a = {1: 5 / (3*c), 2: -2 / (3*c*c)}
I = [(Q(1, 2), Q(-1, 2))]
for j in range(1, 6):
    I.append(lincomb([(Q(j, 2), I[-1]), (-c**j / 2, (0, 1))]))

# Derive both one-variable moments and the triangular integral independently.
tail = (0, Q(1, 2))
m = lincomb([(1, tail)] + [(a[i], I[i]) for i in a])
n = lincomb([(1, tail)] + [(a[i]*a[j], I[i+j]) for i in a for j in a])
k = lincomb((a[i]*a[j] * factorial(i)*factorial(j) / factorial(i+j+1),
             I[i+j+1]) for i in a for j in a)
assert m == (Q(-125, 196), Q(1075, 588))
assert n == (Q(2171875, 86436), Q(-3745825, 86436))
assert k == (Q(15625, 38416), Q(-3384681, 4802000))
print("Exact coefficient identities for m, n and k passed.")

v = exp_minus(2*c)
emin, emax = exp_minus(c)
ec0, ec1 = 1/emax, 1/emin
m0, m1 = enclosure(m, v)
n0, n1 = enclosure(n, v)
k0, k1 = enclosure(k, v)
assert min(m0, n0, k0, m0*m0-B*k1) > 0
r0 = 2*ec0*(m0*m0-B*k1)/n1
r1 = 2*ec1*(m1*m1-B*k0)/n0
assert Q('1.07964337') < r0 <= r1 < Q('1.07964338')
assert 1/r0**2 < Q('0.857906')
print("1.07964337 < R_inf < 1.07964338 and 1/R_inf^2 < 0.857906")

e0, e1 = exp_minus(Q(1))
for ts, T, ratio, count, target in [
        ('0.858', 6, '1.0796345', '0.00000178', '0.000001'),
        ('0.9', 3, '1.0760787', '0.00162', '0.0016'),
        ('1', 2, '1.0532585', '0.006406', '0.0064')]:
    t = Q(ts)
    s0, _ = sqrt_bounds(t)
    t0, t1 = e0**(2*T)/2, e1**(2*T)/2
    assert min(m0-t1, n0-t1, (m0-t1)**2-B*k1) > 0
    lower = 2*ec0*((m0-t1)**2-B*k1)/(n1-t0)
    assert lower > Q(ratio) and s0*lower > 1
    a0 = s0*(s0*lower-1)*(n0-t1)*ec0/(2*T)
    assert a0 > Q(count) > Q(target)
    print(f"t={ts} T={T} R_T > {ratio} count coefficient > {count}")



def atan_bounds(z):
    assert 0 < z < 1
    lo = sum((-1)**j*z**(2*j+1)/(2*j+1) for j in range(14))
    return lo, lo + z**29/29


a0, a1 = atan_bounds(Q(1, 5))
b0, b1 = atan_bounds(Q(1, 239))
pi0, pi1 = 16*a0 - 4*b1, 16*a1 - 4*b0


def root_test(w):
    # Enclose (1+w^2) exp(-2c(w)). Round c outward on a rational grid
    # before Taylor evaluation to keep the integers small.
    t0, t1 = atan_bounds(1/w)
    scale = 10**16
    z0 = Q(((pi0 + 2*t0)*scale)//w, scale)
    z1 = Q(1 + ((pi1 + 2*t1)*scale)//w, scale)
    assert 0 < z0 < z1 < 1
    return (1+w*w)*exp_minus(z1)[0], (1+w*w)*exp_minus(z0)[1]


for B, left, right, bound in [
        (Q(16, 5), '5.84195869', '5.84195870', '0.857629'),
        (Q(48, 5), '18.73125327', '18.73125329', '0.954481')]:
    assert root_test(Q(left))[1] < 4*(B-1)**2 < root_test(Q(right))[0]
    assert (1+Q(right)**2)/(4*B**2) < Q(bound)
    print(f"B={B} omega in ({left}, {right}) inverse square < {bound}")
