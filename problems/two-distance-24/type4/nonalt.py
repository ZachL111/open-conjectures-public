"""Finite binary linear comparisons for one marked octad."""
from itertools import combinations, product
from golrank import construct, bits, support, Span, wt


def add(rows, coeff):
    x = y = 0
    for i in support(coeff):
        a, b = rows[i]
        x ^= a
        y ^= b
    return x, y


def main():
    full, v4, form, low, coeff = construct()
    assert len(v4) == 244
    e = list(zip(low[:12]+low[13:], coeff[:12]+coeff[13:]))
    assert len(e) == 67
    mask = (1 << 2048)-1
    def diff(a):
        return (a ^ (a >> 2048)) & mask
    def anf(x):
        for i in range(11):
            x ^= (x << (1 << i)) & low[1+i]
        return x & mask
    high = bits(i for i in range(2048) if wt(i) == 4)
    small = bits(i for i in range(2048) if wt(i) <= 3)
    assert anf(diff(full[0])) & ~small == 0
    anti = Span()
    p = []
    for i, (x, c) in enumerate(v4):
        a, b = anti.add(diff(x), 1 << i)
        if not a:
            p.append(add(v4, b))
    assert len(p) == 232
    h = []
    for x, c in e[1:12]:
        a, b = anti.reduce(x & mask)
        assert not a
        h.append(add(v4, b))
    tall = Span()
    t = []
    for i, (x, c) in enumerate(p):
        a, b = tall.add(anf(x) & high, 1 << i)
        if not a:
            t.append(add(p, b))
    assert len(t) == 188
    assert not any(form(c, d) for x, c in e for y, d in t)

    # For each pair of the eight quadratic forms, choose a nonzero
    # linear combination. The 81 product spans all equal E*T.
    nums = [0x1ae8c775862449, 0x1ad80fc76e1c36,
            0x49c48b23ea08fa, 0x6b8ec85efcce4b,
            0xa49d8758512bd, 0x34669e9d93825d,
            0x457796a999ad2d, 0x3370fa34ffbdb1]
    mon = sorted(i for i in range(2048) if wt(i) == 2)
    def quad(v):
        x = 0
        for j in support(v):
            a, b = support(mon[j])
            x ^= low[a+1] & low[b+1]
        return x
    def span(family):
        q = Span()
        for x in family:
            for y, _ in t:
                q.add((x & y) & mask)
        return len(q)
    base = Span()
    for x, _ in e:
        for y, _ in e:
            base.add((x & y) & mask)
    assert len(base) == 562
    assert span([x for x, _ in e]) == 1023
    for ch in product([1,2,3], repeat=4):
        q = Span()
        q.data = base.data.copy()
        for i, choice in enumerate(ch):
            u, v = nums[2*i:2*i+2]
            x = quad([u, v, u ^ v][choice-1])
            for y, _ in t:
                q.add((x & y) & mask)
        assert len(q) == 1023
    print('81 spanning tests passed')
    # E*P plus T*T. Establish a common functional, then show that
    # one nonzero combination of three extra rows suffices.
    q = Span()
    for x, c in e:
        for y, d in p:
            a, b = q.add((x & y) & mask, form(c, d))
            assert a or not b
    assert len(q) == 1430
    base = q.data.copy()
    for i,(x,c) in enumerate(t):
        for y, d in t[:i+1]:
            a, b = q.add((x & y) & mask, form(c, d))
            assert a or not b
    assert len(q) == 1475
    assert span([x for x,_ in t]) == 1475
    for x in full:
        assert q.reduce(x & mask, 0) == (0, 0)
    for x, c in e:
        for y, d in h:
            assert q.reduce((x & y) & mask, form(c, d)) == (0, 0)
    chosen = [add(t, i) for i in (
        0x1027c4dc386bbc4cd613e30d8f16adf91b7584a2265b1f5,
        0x78e51067311d8a3c2ce6f447ed4d57b1e2feb89414c343c,
        0x7ce42c818072e8c35bf992dc9e9c616612e7696a6cecc1b)]
    for choice in range(1, 8):
        q.data = base.copy()
        x, c = add(chosen, choice)
        for y, d in t:
            a, b = q.add((x & y) & mask, form(c, d))
            assert a or not b
        assert len(q) == 1475
    print('7 spanning tests and product functional passed')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Use Python with assertions enabled.")
    main()
