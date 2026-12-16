"""Exact thresholds for the first departure from balanced degrees."""
from solver import f, greedy, low_degrees, scale, sign, star_degrees, total


def difference(u, v):
    return total(u, scale(-1, v))


def inc(i, y):
    return difference(f(i, y), f(i-1, y))


def certify():
    # All comparisons are of rational integer combinations of radicals.
    x = difference(inc(16, 1), inc(16, 15))
    y = difference(inc(17, 1), inc(17, 15))
    z = difference(inc(17, 15), inc(17, 16))
    a = total(scale(-14, inc(16, 1)), scale(-1, inc(16, 16)),
              scale(17, inc(17, 15)))
    b = total(a, inc(17, 17), scale(-1, inc(17, 15)))
    for name, val, lo, hi in [
        ("x", x, 12785, 12786), ("y", y, 11929, 11930),
        ("z", z, 900, 901), ("A", a, 10901, 10902), ("B", b, 9126, 9127)
    ]:
        assert sign(total(scale(100000, val), ((1, -lo),))) == 1
        assert sign(total(scale(100000, val), ((1, -hi),))) == -1
        print(lo, "< 100000", name, "<", hi)
    # Borderline transfer from a 16-vertex to a 14-vertex
    loss = total(inc(16, 16), scale(15, inc(16, 15)))
    gain = total(scale(13, inc(15, 1)), inc(15, 14))
    assert sign(difference(loss, gain)) > 0
    count = 0
    for p in range(1, 61):
        for r in range(p+1):
            M = 15*p+r
            winner = low_degrees(p, M)
            assert len(winner) == p and sum(winner) == M
            scores = [greedy([17]*t+[16]*(r-2*t)+[15]*(p-r+t))
                      for t in range(r//2+1)]
            for t in range(1, len(scores)):
                d = difference(scores[t], scores[t-1])
                u = min(p-1, 15*r-14*t+15) - min(p-1, 15*r-14*t+1)
                before = 16*t-15 if t > 1 else 0
                v = 16 + int(t == 1) - min(p-1, 16*t+1) + min(p-1, before)
                w = min(r-t-1, 16*t+1)-min(r-t, before)
                assert d == total(a if t == 1 else b, scale(u,x),
                                  scale(v,y), scale(-w,z))
                assert sign(d) == (-1 if t <= winner.count(17) else 1)
                count += 1
    print(count, "consecutive differences and signs passed")
    print("First exception", (269,251), low_degrees(18, 285))
    count = 0
    for p in range(2, 23):
        for M in range(max(2*p, (p-2)*p+1), max(2*p, (p-2)*p+1)+35):
            def build(a):
                q, r = divmod(M-a, p-1)
                return [a]+[q+1]*r+[q]*(p-1-r)
            seq = [build(a) for a in range((M+p-1)//p, M-2*p+3)]
            scores = [greedy(d) for d in seq]
            delta = [difference(v,u) for u,v in zip(scores,scores[1:])]
            assert all(sign(difference(v,u))>0 for u,v in zip(delta,delta[1:]))
            opts = list(star_degrees(p,M))
            score = greedy(opts[0])
            assert all(sign(difference(s, score))>=0 for s in scores)
            assert [d for d,s in zip(seq,scores) if s==score] == opts
            count += 1
    print(count, "star parameter pairs passed")


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions")
    certify()
