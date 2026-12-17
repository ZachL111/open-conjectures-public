"""Small integer checks for the two additional restrictions."""
if not __debug__:
    raise RuntimeError("enable assertions")


def jacobi(x, n):
    assert n > 1 and n % 2
    x %= n
    z = 1
    while x:
        while x % 2 == 0:
            x //= 2
            if n % 8 in (3, 5):
                z *= -1
        if x % 4 == n % 4 == 3:
            z *= -1
        n, x = x, n % x
    return z if n == 1 else 0


def sigma(p, a):
    return sum(p**j for j in range(a + 1))


for p, witnesses in ((3, [13, 11, 1093, 13, 3851]), (17, [307, 88741]), (19, [3])):
    for i, v in enumerate(witnesses, 1):
        assert sigma(p, 2*i) % v == 0 and jacobi(2, v) == -1
for p, a in [(17, 6), (19, 4)]:
    m = 3**12 * 5**2 * p**a
    s = sigma(3, 12) * sigma(5, 2) * sigma(p, a)
    d = 2*m - s
    assert d > 0 and m * (4*s)**8 > 10**30 * d**8
    print("AM-GM check", p, "minimum", m, "sum", s, "deficiency", d)
for a, v in zip(range(4, 35, 6), (151, 62060021, 3044803, 2347, 59, 151)):
    assert sigma(19, a) % v == 0 and jacobi(-22, v) == -1
print("Jacobi witnesses verified", 14)
