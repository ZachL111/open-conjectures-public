"""Exact finite verification for the odd weird index bound. Python 3.11+."""
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from math import comb, isqrt, prod
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

DIGEST = "6b3407af30791fb706ab4ceada01a649545a8666a2d34e19b7874463829430ff"
D = Q(20035,10000)
C = Q(2001,1000)
A = Q(20027,10000)
U = Q(1000001,1000000)
RULE = {
    315: (675,67500,True),
    1155: (1150,130000,True),
    1365: (1000,60000,False),
    9405: (5700,85000,False),
    33705: (18000,85000,False),
    34335: (18000,85000,False),
}

def adjusted(m):
    if m in (33705,34335):
        q = m//315
        return D*Q(q*q-1,q*q)
    return D

def prime(r):
    return all(r % d for d in range(2,isqrt(r)+1))

def run(path):
    # Pinned, external module by grp06. The original file stays unmodified.
    assert sha256(path.read_bytes()).hexdigest() == DIGEST
    spec = spec_from_file_location("finite", path)
    f = module_from_spec(spec)
    spec.loader.exec_module(f)
    assert f.LIMIT == 78
    f.verify(False,C,400,16384,True)
    for r in range(f.PRIMES[-1]+2,60000,2):
        if prime(r):
            f.PRIMES.append(r)
            f.FACTORS.append(f.FACTORS[-1]*Q(r,r-1))
            f.SQUARES.append(f.SQUARES[-1]*Q(r*r,r*r-1))
    group = f.group
    counts = Counter()

    def refined(parts,i,cap,target):
        for k in (3,4):
            if len(parts) <= k:
                continue
            m = prod(v[-1] for v in parts[:k])
            if m in RULE and parts[k][1] >= RULE[m][0]:
                assert target == D
                correction = prod(Q(v[-1]*v[1],v[-1]*v[1]-1)
                    for v in parts[:k] if v[-1]*v[1]>5000)
                assert D/correction == adjusted(m)
                counts[m] += 1
                return True
        return group(parts,i,cap,target)

    f.group = refined
    f.verify(False,D,49000,5000)
    print("Additional tests",sorted(counts.items()))
    assert counts.keys()==RULE.keys()

def pairs(m):
    low, ceiling, doubled = RULE[m]
    target = adjusted(m)
    ds = [d for d in range(1,m+1) if m%d == 0]
    K = sum(ds)
    L = K-m
    g = m-L
    assert g>=2 and low>=675
    sums = {0}
    for d in ds[:-1]:
        sums |= {i+d for i in sums}
    h = 1+max(set(range(1,L//2+1))-sums)

    def gap(z):
        xs = sorted(z)
        return max(b-a for a,b in zip(xs,xs[1:]))

    assert gap(sums)<=2 and all(i in sums for i in range(h,L-h+1))
    full = sums | {i+m for i in sums}
    assert gap(full)<=g
    W = L-2*h
    assert 0<W<2*low and W*(W+1)>=2*K*g
    assert L*low>2*ceiling and K*low>=g*ceiling
    assert 2*L>m and low**2>ceiling and ceiling>low
    delta = 1-Q(K,m)/target
    slack = target*m*(1-Q(75,ceiling)-Q(75,low**2))-2*m
    assert slack>0 and delta>Q(75,ceiling)
    assert Q(low,low-75)<Q(3,2)
    if doubled:
        assert low>W
        common = {t for t in full if 2*t in full}
        assert max(common)>=W and gap(common)*3<=W+1
        assert 5*((L-h)//2-h)>=W
        mass = Q(0)
        for k in range(75):
            assert Q(1,low)+Q(2,3)*mass+Q(74-k,ceiling)<delta
            mass += Q(1,low+2*k*(W+1))+Q(1,low+(2*k+1)*(W+1))

    tests = 0
    for special in range(1+doubled):
        for j in range(37):
            # Width before pair j+1, and lower bound for p.
            w = W+2*K*j-(2*K-W if special and j else 0)
            a = max(low,w//2+1)
            if a*delta>=75:
                break
            if j or not doubled:
                if special:
                    cost = Q(1,a)+sum(Q(1,min(ceiling,a+max(i*(W+1),
                        (i-2*j)*(w+1)))) for i in range(74))
                else:
                    cost = Q(1+2*j,a)+sum(Q(1,min(ceiling,
                        a+i*(w+1))) for i in range(74-2*j))
                assert cost<delta
            used = j+1
            bonus = max(0,g-K*((1+Q(1,low))**3-1))
            assert K*(1+2*used*ceiling)<a**3*min(slack*a,slack+bonus,g*a)
            # Check each range on which floor(2p/K) is constant.
            while a*delta<75:
                t = 2*a//K
                k = t+2*used+1
                assert k<75
                if special:
                    cost = Q(1,a)+sum(Q(1,min(ceiling,a+i*(W+1))) for i in range(k-1))
                else:
                    cost = Q(k,a)
                assert cost+Q(75-k,ceiling)<delta
                a = ((t+1)*K+1)//2
            tests += 1
        else:
            raise AssertionError("Too many pairs")
    print("Rows",m,"K",K,"g",g,"h",h,"pair tests",tests)
 
def short():
    # Work at X <= 1000. Every omitted divisor on bases >= 37
    # through X is a single prime. Keep these through 400 only.
    X = 1000
    ps = [p for p in range(3,37) if prime(p)]
    qs = [p for p in range(37,401) if prime(p)]
    unit = 10**10
    def up(n,d):
        return (n+d-1)//d
    recip = [0]+[up(unit,v) for v in range(1,X+1)]
    budget = [0]+[up(1000001*unit,10**6*v) for v in range(1,X+1)]
    checked = 0
    maxima = [0,0]
    def pattern(b,s,ds):
        nonlocal checked
        if 1000*s>2001*b:
            return
        checked += 1
        # I(t)-1 <= C b/s -1. Greedily allocate the upper
        # budget to available rows, in order of decreasing value.
        num = 2001*b-1000*s
        den = 1000*s
        left = up(num*unit,den)
        events = {}
        for d in ds:
            events[d] = recip[d]
        for q in qs:
            if left == 0:
                break
            if num*q<den:
                continue
            mass = min(recip[q],left)
            left -= mass
            for d in ds:
                if d*q<=X:
                    events[d*q] = up(mass,d)
        score = 0
        events[3] = events.get(3,0)
        for v,t in sorted(events.items()):
            score += t
            if v<=250 and v>=3:
                maxima[0] = max(maxima[0],score+budget[v])
            maxima[1] = max(maxima[1],score+budget[v])

    def visit(i,b,s,ds):
        if i==len(ps):
            pattern(b,s,ds)
            return
        p = ps[i]
        power = 1
        sigma = 0
        ts = []
        while power<=X:
            sigma += power
            ts.extend(d*power for d in ds if d*power<=X)
            visit(i+1,b*power,s*sigma,ts)
            power *= p
    visit(0,1,1,[1])
    print("Short patterns",checked,"upper bounds with denominator",unit,maxima)
    assert maxima[0]*10000 < 19975*unit
    assert maxima[1]*1000 < 2001*unit


def transfer():
    # Small-cutoff checks and the near-diagonal case.
    assert A*Q(400,401)>Q(19975,10000)
    assert C+U/1000<A and U+1-A*Q(400,401)<Q(1,400)
    assert U/(A*Q(400,401)-1)<Q(400,399)
    assert A*Q(996,997)>U+1
    assert A-401*(A-1-U)<A*Q(400,401)-1
    assert Q(400,399)+U-2 < (A-2)*400
    assert Q(4,3)+Q(1,400)+U/400<A
    for b in range(5,1001,2):
        if sum(d for d in range(1,b+1) if b%d==0)>2*b-2:
            assert Q(sum(d for d in range(1,b+1) if b%d==0),b)>C

    X = 576*2**11
    Z = 100000
    assert comb(75,2)==2775 and comb(75,3)==67525
    assert 2775>U*2774 and 67525>U*67524 and 67525**4<3**41
    assert D*Q(2774,2775)*Q(67524,67525)**2>A
    assert D*(1-Q(21,X))>A
    assert A*Q(Z-1,Z)>2*U and A-U/Z>2
    assert U/2 + Q(3*Z,2*Z-1) < Q(201,100)
    assert Q(11*21,X-1)/(1-Q(2,X+1)) < Q(1,5000)
    upper = D/(1-Q(402,100*Z)-Q(1,5000))
    assert upper<Q(501,250)
    print("Strict upper bound",upper)

if __name__=="__main__":
    for m in RULE:
        pairs(m)
    short()
    transfer()
    run(Path(sys.argv[1]).resolve())
