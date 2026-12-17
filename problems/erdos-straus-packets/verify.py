"""Small reference tests for grouped Euler keys and progression witnesses."""
from math import isqrt, prod
from itertools import product


def sieve(limit):
    good = bytearray([1])*(limit+1)
    good[:2] = bytes(2)
    for i in range(2, isqrt(limit)+1):
        for j in range(i*i, limit+1, i):
            good[j] = 0
    return [i for i,ok in enumerate(good) if ok]


def totients(limit):
    phi = list(range(limit+1))
    for a in range(1,limit+1):
        for b in range(a+a,limit+1,a):
            phi[b] -= phi[a]
    return phi


def batches(seq):
    assert len(seq) >= 2
    i = 0
    while len(seq)-i >= 4:
        yield seq[i:i+2]
        i += 2
    yield seq[i:]


def products(values):
    levels = [values]
    while len(levels[-1]) > 1:
        a = levels[-1]
        levels.append([prod(a[i:i+2]) for i in range(0,len(a),2)])
    return levels


def remainders(A, groups):
    if not groups:
        return []
    tree = products([g for g,f in groups])
    r = [A % tree[-1][0]]
    for layer in reversed(tree[:-1]):
        r = [r[i//2] % m for i,m in enumerate(layer)]
    return r


def height(z,H,g,f):
    x = z
    L = g**H * f
    modulus = g**(H+1)
    for i in range(H+1):
        if pow(x,f,g) == 1:
            return i
        y = (x+(g-1)*pow(x,1+L,modulus)) % modulus
        x,r = divmod(y,g)
        assert r == 0 and x
    raise AssertionError('too many steps')


def keys(values,H,groups):
    tree = products(values)

    def visit(level,index,incoming):
        A = tree[level][index]
        retained = [(g,f) for (g,f),a in zip(incoming,remainders(A,incoming))
                    if pow(a,f,g) != 1]
        if level == 0:
            yield tuple((g,height(A,H,g,f)) for g,f in retained)
            return
        for j in (2*index,2*index+1):
            if j < len(tree[level-1]):
                yield from visit(level-1,j,retained)
    return list(visit(len(tree)-1,0,groups))


def dictionary_candidates(m,rows,B,H):
    groups = [(prod(ps),prod(p-1 for p in ps)) for ps in batches([p for p in sieve(B) if m%p])]
    lookup = {}
    phi = totients(m)[m]
    entries = [e for e in range(1,B+1) if pow(e,phi,m)==1]
    for e,key in zip(entries,keys(entries,H,groups)):
        lookup.setdefault(key,[]).append(e)
    parts = list(batches(rows))
    aggregates = [prod(M for u,d,M in packet) for packet in parts]
    for packet,key in zip(parts,keys(aggregates,H,groups)):
        entries = []
        for h in product(*(range(1+t) for _,t in key)):
            subkey = tuple((g,k) for (g,t),k in zip(key,h) if k)
            entries.extend(lookup.get(subkey,()))
        for row in packet:
            yield row,entries


def marks(m,N,batch):
    result = {p:set() for p in sieve(2*N) if p>N}
    phi = totients(m*N)

    def progression(q,r):
        return (p for p in range(N+1+(r-N-1)%q,2*N+1,q) if p in result)

    def witness(p,u,d,v,c):
        x,y,z = p*u*v*d, u*c*d, v*c*d
        assert x*y*z*m == p*(x*y+x*z+y*z)
        assert y%p and z%p
        result[p].add(1)

    tests = [0,0]
    for (u,d,M),entries in batch:
        q = m*u*d
        for e in entries:
            if e*e > M:
                continue
            for p in progression(q,-e):
                c = (p+e)//q
                v,r = divmod(p*u+c,e)
                tests[0] += 1
                if r == 0:
                    witness(p,u,d,v,c)
            w = pow(e,phi[q]-1,q)
            if e*w%q != 1:
                continue
            for p in progression(q,-w):
                v = (p*e+1)//q
                c,r = divmod(v+u,e)
                tests[1] += 1
                if r == 0:
                    witness(p,u,d,v,c)
    divisors = [[] for _ in range(2*N+1)]
    for a in range(1,2*N+1):
        for b in range(a,2*N+1,a):
            divisors[b].append(a)
    for u in range(1,isqrt(N)+1):
        for v in range(u,N//u+1):
            for e in divisors[u+v]:
                for p in progression(m*u*v,-e):
                    result[p].add(2)
    return result,tests


def direct(m,p):
    types = set()
    for x in range(p//m+1,3*p//m+1):
        a,b = m*x-p,p*x
        for y in range(max(x,b//a+1),2*b//a+1):
            z,r = divmod(b*y,a*y-b)
            if not r:
                assert x <= y <= z
                types.add(sum(not u % p for u in (x,y,z)))
    return types


def check(m,N):
    rows = sorted([(u,d,m*u*u*d+1) for u in range(1,N+1)
                   for d in range(1,N//u+1)],key=lambda row:row[0]*row[1])
    B = isqrt(m*N*N+1)
    batch = list(dictionary_candidates(m,rows,B,3*(m*N*N+1).bit_length()))
    output,tests = marks(m,N,batch)
    # All individual row checks below are independent verifier code only.
    assert [row for row,entries in batch] == rows
    for (u,d,M),entries in batch:
        assert len(entries) == len(set(entries))
        assert all(e in entries for e in range(1,B+1) if not M%e)
    assert all(output[p]==direct(m,p) for p in output)
    print(m,N,len(rows),sum(len(E) for row,E in batch),*tests,len(output))


def test_heights():
    # Independent direct valuations for a pair and two triples.
    def valuation(x,p):
        k = 0
        while not x%p:
            x //= p
            k += 1
        return k
    total = 0
    for ps in ((2,3),(3,5,7),(2,5,13)):
        g,f = prod(ps),prod(p-1 for p in ps)
        for z in list(range(1,4097))+[p**j for p in ps for j in range(1,20)]:
            expected = max(valuation(z,p) for p in ps)
            assert height(z,z.bit_length(),g,f)==expected
            total += 1
    print('group height comparisons',total)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    test_heights()
    print('m N rows candidates first-checks second-checks primes')
    for m in (4,5,8,13):
        for N in (m,17,30,53,97,157):
            check(m,N)
