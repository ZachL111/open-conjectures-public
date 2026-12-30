"""Diagnostics for the critical profile model. No external dependencies."""
from itertools import product, combinations
from random import Random
from fractions import Fraction as F


def pairing(x, y):
    return 1-2*(bin(((x >> 1) & y ^ (y >> 1) & x) & 0x55555555).count('1') % 2)


def form(f, g):
    return sum(a*b*pairing(x,y) for x,a in f.items() for y,b in g.items())


def pair_to_single():
    def norm(f):
        return sum(abs(t) for t in f.values())
    vectors = [dict(enumerate(v)) for v in product((-1,0,1),repeat=4)]
    trials=0
    for a in vectors:
        for b in vectors:
            w = {(x<<2)+z: t*(-1 if z!=1 else 1)
                 for z in range(4) for x,t in (a if z<2 else b).items()}
            assert norm(w)==2*(norm(a)+norm(b))
            assert form(w,w)==8*form(a,b)
            trials+=1
    print("Checked the 2+2 conversion on all",trials,"pairs of signed ternary-valued vectors of length 4.")


def combine_singles():
    rng=Random(23)
    for d in range(1,4):
        q=1<<d
        L=[sum(((x>>i)&1)<<(2*i) for i in range(d)) for x in range(q)]
        offsets=[x<<1 for x in L]
        for a in offsets:
            for b in offsets:
                f={x^a:pairing(x,a) for x in L}
                g={x^b:pairing(x,b) for x in L}
                assert form(f,g)==(q*q if a==b else 0)
        for repeat in range(10):
            fs=[dict(enumerate([rng.randrange(-8,9) for _ in range(4)])) for _ in L]
            h={((x^a)<<2)+z:t*pairing(x,a) for f,a in zip(fs,offsets)
               for x in L for z,t in f.items()}
            assert len(h)==q*q*4
            assert form(h,h)==q*q*sum(form(f,f) for f in fs)
            assert sum(map(abs,h.values()))==q*sum(sum(map(abs,f.values())) for f in fs)
    print("Checked signed coset cancellation and mass for 2, 4, 8 separate copies.")


def odd_sampling():
    v=range(4)
    classes=[[dict.fromkeys(s,1) for s in combinations(v,r)] for r in range(5)]
    for i,A in enumerate(classes):
        assert sum(form(a,a) for a in A)==i*len(A)
        for j,B in enumerate(classes):
            assert F(sum(form(a,b) for a in A for b in B),len(A)*len(B))==F(i*j,4)
    print("Checked all fixed-size one-fibre and cross-fibre random sampling expectations in dimension 2.")


def transform():
    # Truncation identity on a finite level using D and C as alternating bits.
    rng=Random(29)
    for d in range(1,5):
        q=1<<d
        values=[rng.randrange(-99,100) for _ in range(q*q)]
        def W(xs):
            return [sum(t*pairing(x,y) for x,t in enumerate(xs)) for y in range(q*q)]
        spectrum=W(values)
        assert W(spectrum)==[q*q*t for t in values]
        for j in range(d+1):
            disallowed=sum(1<<(2*i) for i in range(j,d))
            Nj=[t for t in range(q*q) if not t&disallowed and t%(1<<(2*j))==0]
            Kj=[t for t in range(q*q) if not t&disallowed]
            assert len(Nj)==q//(1<<j) and len(Kj)==q*(1<<j)
            clipped=[s if x in Kj else 0 for x,s in enumerate(spectrum)]
            assert W(clipped)==[q*(1<<j)*sum(values[x^t] for t in Nj) for x in range(q*q)]
    print("Checked all truncation identities through level 4.")


def rounding():
    trials=0
    for k in range(1,33):
        for m in [0,1,3,4]:
            # Any cross-column with c equal to its sum can be used.
            c=m-2*(m//3)
            for q in [1,2,4,8]:
                for t in range(1,q*k):
                    y=F(t,k)
                    w,a=divmod(t,k)
                    cost=2*c*q*t-t*t+2*k*y*y
                    exact=2*c*q*t-t*t+2*((k-a)*w*w+a*(w+1)**2)
                    assert 0 <= (exact-cost)/4 == F(a,2)*(1-F(a,k)) <= F(k,8)
                    trials+=1
    print("Verified the free-block rounding formula on",trials,"cases.")


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    pair_to_single()
    combine_singles()
    odd_sampling()
    transform()
    rounding()
    print("These finite checks do not replace the proof.")
