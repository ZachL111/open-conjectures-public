"""Pure degree-five products for an octad marking.
Uses the companion golrank.py unchanged.
"""
from golrank import Span, bits, construct, messages, support, wt


def main():
    _, v4, form, low, _ = construct()
    mask = (1 << 2048) - 1
    quartic = bits(i for i in range(2048) if wt(i) == 4)

    def high(f):
        # The upper bits vanish exactly for a pure function.
        # The lower bits test quartic coefficients on epsilon = 0.
        g = f & mask
        for i in range(11):
            g ^= (g << (1 << i)) & low[i+1]
        return ((f ^ (f << 2048)) & (mask << 2048)) | (g & quartic)

    space = Span()
    t = []
    for i,(f,c) in enumerate(v4):
        rem, comb = space.add(high(f), 1 << i)
        if not rem:
            x = y = 0
            for j in support(comb):
                x ^= v4[j][0]
                y ^= v4[j][1]
            assert not high(x)
            t.append((x & mask,y))
    assert len(t) == 188

    rho = Span()
    for i,(f,c) in enumerate(t):
        for g,d in t[:i+1]:
            rem, v = rho.add(f & g, form(c,d))
            assert rem or not v
    assert len(rho) == 1475
    words = messages()
    vectors = set()
    labels = 0
    for u,word in enumerate(words):
        if wt(word) != 8:
            continue
        labels += 1
        f = bits(j for j,x in enumerate(words[:2048]) if wt(x & word) & 4)
        vector = 0
        for i in range(11):
            rem, v = rho.reduce(f & low[i+1])
            assert not rem
            vector |= v << i
        assert vector == (u & 2047)
        vectors.add(vector)
    assert labels == len(vectors) == 759
    print('Distinct octad vectors', len(vectors))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Use Python with assertions enabled.')
    main()
