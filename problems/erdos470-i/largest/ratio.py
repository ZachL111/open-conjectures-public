"""The largest deficient index on the six small prime bases. Exact arithmetic."""
from fractions import Fraction as Q
from math import gcd, prod

if not __debug__:
    raise RuntimeError("Enable assertions")

ps = (3, 11, 13, 23, 29, 31)
minimum = (9, 4, 4, 3, 3, 3)
top = prod(Q(p,p-1) for p in ps)
floor = 2 * (1-Q(1,100000))**2
assert top == Q(268801,134400)
assert all(top*(1-Q(1,p**a)) <= floor for p,a in zip(ps,minimum))
assert prod(p**a for p,a in zip(ps,minimum)) == 72760893843748120242414039

def index(p,a):
    return Q(p**(a+1)-1,(p-1)*p**a)

def visit(exponents, upper, fixed=()):
    global calls, best
    calls += 1
    if upper < 2:
        best = max(best,upper)
        return
    open_indices = [j for j in range(len(ps)) if j not in fixed]
    low = upper * prod(1-Q(1,ps[j]**(exponents[j]+1)) for j in open_indices)
    if low >= 2:
        return
    j = min(open_indices,key=lambda i:ps[i]**(exponents[i]+1))
    visit(exponents,upper*(1-Q(1,ps[j]**(exponents[j]+1))),fixed+(j,))
    visit(exponents[:j]+(exponents[j]+1,)+exponents[j+1:],upper,fixed)

calls = 0
best = 0
visit(minimum,top)
assert calls == 97 and best < 2
assert 4/(2-best) < 479748998
print("nodes",calls,"maximum upper ratio",best,"second prime below",4/(2-best))

coprime = (12,4,4,4,4,6)
for p,lo,hi in zip(ps,minimum,coprime):
    for a in range(lo,hi):
        assert gcd(prod(ps),(p**(a+1)-1)//(p-1)) > 1
assert gcd(prod(ps),(11**6-1)//10) > 1
assert prod(index(p,6 if p==11 else a) for p,a in zip(ps,coprime)) > 2
bound = top*(1-Q(1,11**5))
assert bound == Q(865808021,432905088)
assert 4/(2-bound) < 803537
print("coprime ratio at most",bound,"second prime below",4/(2-bound))

# A second interval certificate, independent of the C++ seed scan.
def check_interval(seed, expected=26611299, B=20, G=5, holes=(2,5,6,7,8,18,19)):
    m = prod(seed)
    ds = [1]
    for p in ps:
        base = list(ds)
        while seed.count(p):
            seed.remove(p)
            base = [x*p for x in base]
            ds += base
    assert not seed and len(ds)==len(set(ds)) and max(ds)==m
    ds.sort()
    bits = 1
    for x in ds[:-1]:
        bits |= bits << x
    L = sum(ds[:-1])
    T = L - 2*B + 1
    assert m == expected and T*2 >= m and T >= 31*G
    assert (bits >> B) & ((1 << T)-1) == (1 << T)-1
    assert [x for x in range(B) if not (bits>>x & 1)] == list(holes)
    def gap(weights):
        s = g = 0
        for w in weights:
            g = max(g,w-s)
            s += w
        return g
    assert gap(ds[:-1]) == G
    for p in ps:
        row = [x for x in ds if x%p]
        a = row.pop()
        length = sum(row)
        assert (m//a)*p*gap(row) <= T
        assert 2*p*length >= a and (5 if p==3 else 3)*length >= a
    print("interval",m,"B",B,"gap",G,"width",T)
check_interval([3]+list(ps))

# Second support. The prescribed powers at 5, 11, 17 and 31 are fixed.
ps = (5,7,11,13,17,19,29,31)
minimum = (1,5,4,4,2,3,3,1)
fixed = (0,2,4,7)
top = prod(index(p,minimum[j]) if j in fixed else Q(p,p-1) for j,p in enumerate(ps))
assert top == Q(7083111061,3541555413)
assert all(top*(1-Q(1,p**minimum[j])) <= floor for j,p in enumerate(ps) if j not in fixed)
assert prod(p**a for p,a in zip(ps,minimum)) > 5*10**25
calls = 0
best = 0
visit(minimum,top,fixed)
assert calls == 29 and best < 2
assert 4/(2-best) < 498136262
print("nodes",calls,"maximum upper ratio",best,"second prime below",4/(2-best))

# In case B the excess is ten. The following powers are then forbidden.
for p, rejected in [(7,[5,6,8,9]), (13,[5]), (19,[5]), (29,[5,6])]:
    for a in rejected:
        assert gcd(prod(ps[1:]),(p**(a+1)-1)//(p-1)) > 1
assert prod(index(p,a) for p,a in zip(ps,(1,10,4,6,2,6,7,1))) > 2
assert max(7**8,13**5,19**5) < 29**5
sharper = top*(1-Q(1,29**5))
assert 0 < 2-sharper and 4/(2-sharper) < 128398866
print("case B after the excess test, second prime below",4/(2-sharper))

# Seed at the first six bases. Introduce the next two using the interval lemma.
ps = ps[:6]
check_interval(list(ps),1616615,16,4,[2,3,4,9,10,15])
