"""Independent finite checks for the three explicit nine-cycle alphabets."""
from collections import Counter
from itertools import product

if not __debug__:
    raise RuntimeError("Please leave assertions enabled")

Z = range(9)
W = set(product(Z, repeat=3))
T = {(y,z) for y,z in product(Z, repeat=2) if (z-4*y)%9 in {0,2}}
core = {(x,y,z) for x in Z for y,z in T}
planes = {(u,v,c): {(x,y,(u*x+v*y+c)%9) for x,y in product(Z, repeat=2)}
          for u,v in product((-4,-2,2,4), repeat=2) if abs(u)!=abs(v)
          for c in Z}
P = planes[2,4,0]

def close(p,q):
    return all((x-y)%9 in (0,1,8) for x,y in zip(p,q))

assert len(T)==18 and len(planes)==72
assert all(not close(p,q) for p,q in product(T, repeat=2) if p!=q)
assert all(not close(p,q) for p,q in product(P, repeat=2) if p!=q)

def cube(x,y,r):
    return {(i%9,j%9,k%9) for i,j,k in
            product((x,x+1),(y,y+1),(4*y+r,4*y+r+1))}

def check(label,pairs,starts,drop,n,expected):
    covers = [cube(x,y,r) for x,y in product(Z, repeat=2) for r in pairs[x]]
    assert len(covers)==162 and all(len(C)==8 for C in covers)
    R = {p for p,v in Counter(u for C in covers for u in C).items() if v>=2}
    if drop is not None:
        assert drop in R
        R.remove(drop)
    assert core<=R and P<=R and len(R)==n
    ordinary = [cube(x,y,r) for x,y in product(starts,Z) for r in pairs[x]]
    assert len(ordinary)==90 and R<=set.union(*ordinary)
    assert {key for key,plane in planes.items() if plane<=R} == expected
    print(label, n, 'symbols, planes', sorted(expected), 'full lines',len(T),
          'half-weight cubes',len(covers),'ordinary cubes',len(ordinary))

A = [(0,2)]*9
A[1]=A[2]=(-1,1)
check('symmetric',A,(1,3,5,7,8),None,630,{(2,4,0),(-2,4,8)})
check('one deletion',A,(1,3,5,7,8),(0,0,8),629,{(2,4,0)})
B = [(0,2)]*9
B[1]=(4,2)
B[2]=(-1,1)
check('unique symmetric',B,(0,2,4,6,8),None,621,{(2,4,0)})

# Represent the alphabet by a 729-bit integer, testing its planes
# without projecting them to the quotient by translations.
def bitset(words):
    return sum(1 << (81*x+9*y+z) for x,y,z in words)

plane_bits = [bitset(S) for S in planes.values()]
families = set()
counts = Counter()
for j in (2,3,4):
    for a,b in product(set(Z)-{0,2},repeat=2):
        if a==b:
            continue
        missing = [(a,b)] + [(a,)]*(j-1) + [(a,b)] + [(b,)]*(8-j)
        for shift in Z:
            key = bitset((x,y,z) for x,y,z in W
                         if (z-4*y)%9 not in missing[(x-shift)%9])
            assert key.bit_count()==630 and bitset(core)&key==bitset(core)
            n = sum(p&key==p for p in plane_bits)
            if n:
                assert key not in families
                families.add(key)
                counts[n]+=1
assert len(families)==810 and counts=={2:450,4:270,6:90}
print('630-point alphabets by number of planes', sorted(counts.items()))
