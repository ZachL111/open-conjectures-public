"""Small independent checks for Exact supersaturation for Eventown.

Python 3.8+ standard library. All computations use integers.
"""

from itertools import product


def bits(x):
    return bin(x).count("1")


def formula(M, R, b):
    if M <= b or R == b:
        return 0
    ell, a = divmod(M - b, R - b)
    numerator = ell * (ell - 1) * R * (R - b) + 2 * ell * R * a
    assert numerator % 4 == 0
    return numerator // 4


def exhaustive_families(n):
    # Work with original subsets of [n]. No quotient or symplectic coordinates.
    E = [s for s in range(1 << n) if bits(s) % 2 == 0]
    N = len(E)
    neighbors = [sum(1 << j for j, y in enumerate(E)
                     if bits(x & y) % 2) for x in E]
    least = [N * N] * (N + 1)
    least[0] = 0
    selected = count = 0
    for step in range(1, 1 << N):
        bit = step & -step
        degree = bits(neighbors[bit.bit_length() - 1] & selected)
        count += -degree if selected & bit else degree
        selected ^= bit
        M = bits(selected)
        least[M] = min(least[M], count)
    R, b = 1 << (n // 2), (1 if n % 2 else 2)
    assert least == [formula(m, R, b) for m in range(N + 1)]
    print(f"n={n}   all {1 << N} even-set families   minima {least}")


def walsh_matrix(n):
    N = 1 << n
    return [[(-1) ** (bits(x & y) % 2) for x in range(N)]
            for y in range(N)]


def walsh_residues(W, r):
    # Add one whole cyclic subgroup at a time, stopping at the first
    # repeat of the old subgroup. Rows directly generate the Walsh image.
    residues = {bytes(len(W))}
    for row in W:
        new = set()
        for j in range(1, r):
            delta = bytes(j * x % r for x in row)
            if delta in residues:
                break
            for v in residues:
                new.add(bytes((a + b) % r for a, b in zip(v, delta)))
        residues.update(new)
    return residues


def check_lifting():
    # The omitted cases r=1 and r=N are immediate in all dimensions.
    for n in range(2, 5):
        W = walsh_matrix(n)
        N = len(W)
        for a in range(1, n):
            r = 1 << a
            image = walsh_residues(W, r)
            below = 0
            for v in image:
                h = [x if 2 * x <= r else x - r for x in v]
                if 2 * sum(x * x for x in h) >= N * r:
                    continue
                # Check all possible ties at once. Below the threshold
                # an exact integral lift has no entry of size r/2.
                assert 2 * max(map(abs, h)) < r
                assert all(sum(x * y for x, y in zip(row, h)) % N == 0
                           for row in W)
                below += 1
            print(f"Walsh dimension {n}, modulus {r}   "
                  f"{len(image)} residues   {below} below threshold")


def symplectic_matrix(q):
    def entry(i, j):
        u, x = divmod(i, q)
        v, y = divmod(j, q)
        return (-1) ** (bits((u & y) ^ (v & x)) % 2)
    return [[entry(i, j) for i in range(q * q)] for j in range(q * q)]


def integral_tests():
    total = 0
    q = 2
    H = symplectic_matrix(q)
    for f in product(range(-3, 4), repeat=4):
        Q = q * sum(x * x for x in f) - sum(
            f[i] * H[i][j] * f[j] for i in range(4) for j in range(4))
        a = sum(f) % q
        assert Q >= a * (q - a)
        total += 1

    # Test all subsets of the nonzero points for q=4 with several signed
    # integer weights at zero. Compute the quadratic form from row sums.
    q = 4
    N = q * q
    H = symplectic_matrix(q)
    T = [0] * N
    selected = quadratic = 0
    for step in range(1 << (N - 1)):
        if step:
            bit = step & -step
            i = bit.bit_length()
            change = -1 if selected & bit else 1
            quadratic += 1 + 2 * change * T[i]
            T = [x + change * y for x, y in zip(T, H[i])]
            selected ^= bit
        size = bits(selected)
        for z in range(-2, 7):
            a = (size + z) % q
            Q = q * (size + z * z) - (quadratic + 2 * z * size + z * z)
            assert Q >= a * (q - a)
            total += 1
    print(f"Integral symplectic tests   {total}")


def spread_tests():
    for d, poly in enumerate((0b11, 0b111, 0b1011, 0b10011, 0b100101), 1):
        q = 1 << d

        def mul(x, y):
            result = 0
            while y:
                if y & 1:
                    result ^= x
                y >>= 1
                x <<= 1
                if x & q:
                    x ^= poly
            return result

        table = [[mul(x, y) for x in range(q)] for y in range(q)]
        assert all(len(set(row)) == q for row in table[1:])
        points = [(0, t) for t in range(q)]
        for slope in range(q):
            points.extend((x, table[slope][x]) for x in range(1, q))
        assert len(set(points)) == q * q
        # Nonzero linear functional = constant coefficient.
        for b in (1, 2):
            edges = 0
            order = [p for p in points for _ in range(b)]
            for m, (x, y) in enumerate(order, start=1):
                edges += sum((table[x][v] ^ table[u][y]) & 1
                             for u, v in order[:m - 1])
                assert edges == formula(m, b * q, b)
            print(f"Spread q={q}, b={b}   all {len(order)} nonempty prefixes")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions must be enabled.")
    for n in range(1, 6):
        exhaustive_families(n)
    check_lifting()
    integral_tests()
    spread_tests()
    print("All finite checks passed.")
