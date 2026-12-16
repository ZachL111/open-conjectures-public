"""Check the two posterior inequalities on finite joint laws using fractions."""
from fractions import Fraction as Q
from itertools import product


def cap(k, v, value):
    """value <= F_k(v), without extracting a root."""
    assert v >= 1
    if k == 0:
        assert value <= 1
    else:
        assert value <= k + 1 and v * (k + 1 - value)**k >= k**k


def check():
    # Cells of the final filtration. The two rows give the weights on C
    # and on its complement. A conditional mark on C has constant chance
    # rho; on its complement the mark can select any collection of cells.
    groupings = [
        ((0,0,0,0), (0,0,1,1), (0,1,2,3)),
        ((0,1,1,1), (0,1,2,3)),
        ((0,0,0,1), (0,0,1,2), (0,1,2,3)),
    ]
    records = marked = 0
    for law in product(range(3), repeat=8):
        a, b = law[:4], law[4:]
        c = sum(a)
        if not c:
            continue
        total = c + sum(b)
        for filtration in groupings:
            k = len(filtration) - 1
            h = [Q(0)]*4
            for partition in filtration:
                for label in set(partition):
                    cell = [i for i,j in enumerate(partition) if j==label]
                    x = sum(a[i] for i in cell)
                    y = sum(b[i] for i in cell)
                    if x:
                        for i in cell:
                            h[i] = max(h[i], Q(x,x+y))
            on = sum(z*w for z,w in zip(h,a))
            off = sum(z*w for z,w in zip(h,b))
            cap(k, on * total / (c*c), (on + off)/c)
            records += 1
            masks = product(*[(0,t) if t else (0,) for t in b])
            for weights in masks:
                cost = sum(z*w for z,w in zip(h,weights))
                for rho in (Q(0),Q(1,2),Q(1)):
                    v = rho + Q(sum(weights),c)
                    value = (rho * on + cost) / c
                    if v <= 1:
                        assert value <= v
                    else:
                        cap(k,v,value)
                    marked += 1
    print("Posterior experiments",records)
    print("Target restrictions",marked)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    check()
