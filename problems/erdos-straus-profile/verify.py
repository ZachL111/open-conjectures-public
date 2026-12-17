"""Grouped Type I filter. Reference-sized exact tests, not a speed benchmark."""
from math import gcd, isqrt, prod


def sieve(limit):
    good = bytearray([1])*(limit+1)
    good[:2] = bytes(2)
    for i in range(2, isqrt(limit)+1):
        for j in range(i*i, limit+1, i):
            good[j] = 0
    return [i for i,ok in enumerate(good) if ok]


def products(values):
    levels = [values]
    while len(levels[-1]) > 1:
        a = levels[-1]
        levels.append([prod(a[i:i+2]) for i in range(0,len(a),2)])
    return levels


def remainders(C, levels):
    r = [C % levels[-1][0]]
    for layer in reversed(levels[:-1]):
        r = [r[i//2] % m for i,m in enumerate(layer)]
    return r


def keys(rows,B,H):
    primes = sieve(B)
    groups = [prod(primes[i:i+2]) for i in range(0,len(primes),2)]
    if len(primes) % 2:
        groups[-2] *= groups[-1]
        groups.pop()
    J = (B-1).bit_length()
    A = prod(rows)
    P = prod(groups)
    Q = A//gcd(A,pow(P,A.bit_length(),A))
    values = list(range(1,B+1))+rows
    tree = products(values)
    result = [[] for _ in values]
    cap = 32
    while len(sieve(cap)) < H*J+1:
        cap *= 2
    moduli = sieve(cap)[:H*J+1]
    for j in range(J+1):
        data = [0]*len(values)
        tests = set()
        for ell in moduli:
            partition = {}
            for b,p in enumerate(groups):
                key = (b >> (J-j)) % ell
                partition[key] = partition.get(key,1)*p
            tests.update(partition.values())
            # No later tests are needed once a modulus separates all prefixes.
            if ell > ((len(groups)-1) >> (J-j)):
                break
        for R in sorted(tests):
            C = Q*(P//R)**H
            for _ in range(H):
                data = [2*a+bool(b) for a,b in zip(data,remainders(C,tree))]
                C *= R
        for row,mask in zip(result,data):
            row.append(mask)
    return result[:B], result[B:]


def collect(A, B, H):
    entries,queries = keys(A,B,H)
    root = {}
    for e,entry in enumerate(entries,1):
        node = root
        for x in entry:
            node = node.setdefault(x,{})
        node.setdefault(None,[]).append(e)

    def traverse(node,query,j):
        if j == len(query):
            yield from node[None]
        else:
            for mask,child in node.items():
                if not mask & ~query[j]:
                    yield from traverse(child,query,j+1)
    return [list(traverse(root,q,0)) for q in queries]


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
    uv = [(u,d) for u in range(1,N+1) for d in range(1,N//u+1)]
    rows = [m*u*u*d+1 for u,d in uv]
    B = isqrt(m*N*N+1)
    candidates = collect(rows,B,(m*N*N+1).bit_length())
    marks = {p:set() for p in range(N+1,2*N+1)}

    def mark(q,f,t):
        for p in range(N+1+(-f-N-1)%q,2*N+1,q):
            marks[p].add(t)
    total = 0
    for (u,d),M,vals in zip(uv,rows,candidates):
        assert len(vals) == len(set(vals))
        found = {e for e in vals if not M % e}
        assert found == {e for e in range(1,B+1) if not M % e}
        for e in found:
            if e*e <= M:
                total += 1
                mark(m*u*d,e,1)
                mark(m*u*d,pow(e,-1,m*u*d),1)
    for u,v in uv:
        if u <= v:
            for e in range(1,u+v+1):
                if not (u+v)%e:
                    mark(m*u*v,e,2)
    interval = [p for p in sieve(2*N) if p>N]
    assert all(marks[p] == direct(m,p) for p in interval)
    print(m,N,len(rows),sum(map(len,candidates)),total,len(interval))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    print('m N rows candidates small-divisors primes')
    for m in (4,5,8,13):
        for N in (17,30,53,97):
            check(m,N)
