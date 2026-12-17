"""Finite checks for the exact-weight spectrum. No limiting estimates inferred."""
from collections import Counter
from math import comb


def tree(a, k):
    leaves = {a: 0}
    for _ in range(k):
        leaves = {**{2*x: r for x,r in leaves.items()},
                  **{(2*x-1)//3: r+1 for x,r in leaves.items() if x % 3 == 2}}
    return leaves


def words(a, k):
    for mask in range(1 << k):
        steps = [j+1 for j in range(k) if (mask >> j) & 1]
        num = (a << k) - sum(3**j << (k-s) for j,s in enumerate(steps))
        leaf, rem = divmod(num, 3**len(steps))
        if not rem:
            yield leaf, len(steps)


def checks(k, roots):
    total = Counter()
    lo = [1 << k]*(k+1)
    hi = [0]*(k+1)
    count = 0
    for a in roots:
        if a % 3 == 0:
            continue
        leaves = tree(a, k)
        trial = list(words(a, k))
        assert len(trial) == len(leaves) and dict(trial) == leaves
        assert all(n*a > 0 for n in leaves)
        counts = Counter(r for x,r in leaves.items() if x % 3)
        for r in range(k+1):
            lo[r] = min(lo[r], counts[r])
            hi[r] = max(hi[r], counts[r])
        total.update(counts)
        count += 1
    print(k, count, lo, hi)
    return total


def correction(l, t):
    # All residues of h tested using a fixed word X.
    d, D = l+2, t+4
    M = 3**d
    E = 2*M
    block = [1]*(l-1)+[t-l+1]
    def numerator_mod(u):
        w = [2+2*u, 2-2*u+E*(u != 0)] + block
        assert sum(w) == D+E*(u != 0) and min(w) > 0
        c = 0
        for j,g in enumerate(w):
            c = (pow(2,g,3*M)*c+3**j) % (3*M)
        return c
    c0 = numerator_mod(0)
    repair = {}
    for u in range(M):
        inc = numerator_mod(u)-c0
        assert inc % 3 == 0 and inc//3 % M not in repair
        key = inc//3 % M
        assert key == pow(2,t+2,M)*((pow(4,-u,3*M)-1)//3) % M
        repair[key] = u
    assert len(repair)==M and repair[0]==0
    for z in range(M):
        root = 1+3*z
        difference = (root << D)-c0-M
        assert difference % 3 == 0
        u = repair[difference//3 % M]
        assert (root*pow(2,D+E*(u!=0),3*M)-numerator_mod(u)-M) % (3*M) == 0
    print(l,t,M)



def apply_word(z,w):
    a = 1+3*z
    for g in w:
        a,r = divmod((a << g)-1,3)
        assert not r and a%3
    z,r = divmod(a-1,3)
    assert not r
    return z


def lists(s):
    from itertools import product
    P = 3**s
    d = {b:[] for b in range(P)}
    for w in product(range(1,19),repeat=s):
        A,C = 0,0
        for j,g in enumerate(w):
            C = (C << g)+3**j
            A += g
        a = (C+P)*pow(2,-A,3*P)%(3*P)
        if a%3 == 1:
            b = (a-1)//3
            if len(d[b]) < 2+b%3:
                d[b].append(w)
    assert min(map(len,d.values())) >= 2
    return d


def test_chain(s,depth):
    from fractions import Fraction
    P = 3**s
    d = lists(s)
    K = P**depth
    marginal = [Fraction(0) for _ in range(K)]
    for z in range(P*K):
        b = z%P
        for w in d[b]:
            y = apply_word(z,w)
            assert y == ((z//P)<<sum(w))+apply_word(b,w)
            marginal[y%K] += Fraction(1,len(d[b]))
    assert all(x==P for x in marginal)

    # Check that each word string specifies exactly one initial residue
    # and that distinct words yield distinct fixed-total translations.
    codes = {}
    for z in range(K):
        stack = [(z,())]
        offsets = set()
        while stack:
            y,w = stack.pop()
            if len(w) == s*depth:
                assert w not in codes and (sum(w),y) not in offsets
                codes[w] = z
                offsets.add((sum(w),y))
                continue
            for v in d[y%P]:
                stack.append((apply_word(y,v),w+v))
    assert len(codes)==sum(map(len,d.values()))**depth
    print('block',s,'rounds',depth,'residues',K,'strings',len(codes))


def stopping(n):
    k,r = 0,0
    while n!=1:
        assert k <= 1024
        assert n>0
        r += n%2
        n = (3*n+1)//2 if n%2 else n//2
        k += 1
    return k,r


def octave():
    for k in (12,20,28,36):
        leaves = tree(4,k)
        seen = set()
        for y,r in leaves.items():
            X = (4<<k)//3**r+1
            n,t = y,0
            while n<X:
                n *= 2
                t += 1
            assert X<=n<2*X and n not in seen
            assert stopping(n)==(k+t+2,r)
            seen.add(n)
        print('depth',k,'padded',len(seen),'maximum-weight',max(leaves.values()))



def check_adjustments():
    # Test one shared clock pair per group of inputs, in every unit class.
    # Start with every pruned odd predecessor of 4 at depth 20.
    trials = 0
    for g in range(1,5):
        P = 3**g
        J = 6*P
        X = 1<<(J+33)
        reverse = {pow(2,f,9*P):f for f in range(1,J+1)}
        assert len(reverse)==J
        images = set()
        clocks = {}
        for y,r in tree(4,20).items():
            if y%2==0 or y%3==0:
                continue
            delta = (9*X//y).bit_length()
            assert delta > J and 9*X <= y<<delta < 18*X
            if (y<<delta)<9*X+(1<<J)+3:
                continue
            for b in range(1,P):
                if b%3==0:
                    continue
                f = reverse[((y<<delta)-3-9*b)%(9*P)]
                x,rem = divmod((y<<delta)-(1<<f)-3,9)
                assert rem==0 and x%P==b and X<=x<2*X and x%2
                assert stopping(x)==(22+delta,r+2)
                assert x not in images
                images.add(x)
                clocks.setdefault((delta,r),Counter())[b] += 1
                trials += 1
        for counts in clocks.values():
            assert len(counts)==2*P//3 and len(set(counts.values()))==1
        print('modulus',P,'adjusted starts',len(images),'shared pairs',len(clocks))
    assert trials>0


def check_patterns():
    from itertools import permutations, product
    # Cyclic windows from words of block type one copy of each listed pair.
    alphabet = tuple(product((1,2,3), (1,2)))
    marginal = Counter(x for pair in alphabet for x in pair)
    checked = 0
    for p in permutations(alphabet):
        w = sum(p,())
        assert Counter(w)==marginal
        counts = Counter(zip(w,w[1:]+w[:1]))
        assert all(counts[pair]>=1 for pair in alphabet)
        for j in range(1,7):
            q = (2,2)+w+(2,2)+w
            a = Counter((q+q)[i:i+j] for i in range(len(q)))
            b = Counter((w+w)[i:i+j] for i in range(len(w)))
            diff = sum(abs(a[k]*len(w)-b[k]*len(q)) for k in a.keys() | b.keys())
            assert diff<=2*(j+2)*len(w)*2
        checked += 1
    print('fixed-type cyclic word comparisons',checked)


def thresholds():
    # Exact integer comparisons for the positive entropy root.
    # H(p/q)>p/q log 3 exactly when q^q>(3p)^p(q-p)^(q-p).
    def above(p,q):
        return pow(q,q)>pow(3*p,p)*pow(q-p,q-p)
    assert above(60908,100000) and not above(60909,100000)
    from decimal import Decimal as D,localcontext
    with localcontext() as ctx:
        ctx.prec = 48
        lo,hi = D('.60908'),D('.60909')
        for _ in range(110):
            a = (lo+hi)/2
            if -(3*a).ln()*a-(1-a)*(1-a).ln()>0:
                lo = a
            else:
                hi = a
        coeff = 1/(D(2).ln()-a*D(3).ln())
        print('numerical theta',format(a,'.14f'),'shortcut',format(coeff,'.12f'),
              'ordinary',format((1+a)*coeff,'.12f'))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    print('depth roots minimum-by-weight maximum-by-weight')
    for k in range(8):
        totals = checks(k, range(3**(k+1)))
        assert all(totals[r] == 2*3**(k-r)*comb(k,r) for r in range(k+1))
    print('signed sample from -25 to 25')
    for k in (9, 12, 14):
        checks(k, range(-25, 26))
    print('block length, block sum, repairs tested')
    for l,t in ((1,4),(2,7),(3,13),(5,15)):
        correction(l,t)
    for s,h in ((1,4),(2,3),(3,2)):
        test_chain(s,h)
    octave()
    check_adjustments()
    check_patterns()
    thresholds()
