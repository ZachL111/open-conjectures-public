"""Squarefree replay of the special offset case from ../structure/cluster."""
from math import isqrt
from itertools import combinations

if not __debug__:
    raise RuntimeError("Enable assertions for verification.")

M = 815634435
S = 2*M-6
U = 4*M//3-47
Q = 3*M//2-81
L = M-4
R = 2*M-40
assert M == 1155*547*1291 and S == 2304*548*1292
assert M % 12 == 3 and S % 12 == 0


def primes(a,b):
    return [x for x in range(a,b+1)
            if all(x%t for t in range(2,isqrt(x)+1))]


assert primes(M-10,M+26) == [L,M+26]
assert primes(U,4*M//3) == [U]
assert primes(Q,3*M//2+5) == [Q]
assert M*(M+26+2*L) < 3*L*(M+26)
assert M*(3*M//2+5+3*L) < 3*L*(3*M//2+5)
assert M*((L+M+26)*R+2*L*(M+26)) < 3*L*(M+26)*R
assert 2*M*L*(M+26)**2 - S*(L+1)*(M+27)**2 > 100

# Test each possible x = M + 12i, including the lower boundary.
offsets = (-2,2,4,8)
start = M-12
length = (U+2-start)//12+1
small = primes(5,isqrt(U+10))
rows = []
for offset in offsets:
    flags = bytearray(b'\1')*length
    assert (start+offset)%2 and (start+offset)%3
    for a in small:
        i = (-(start+offset)*pow(12,-1,a)) % a
        flags[i::a] = bytes((length-1-i)//a+1)
    rows.append(flags)

count = 0
for i,flags in enumerate(zip(*rows)):
    if sum(flags) < 3:
        continue
    x = start + 12*i
    possible = [x+b for b,f in zip(offsets,flags) if f]
    for p,q,r in combinations(possible,3):
        if not (L <= p <= U):
            continue
        count += 1
        m = M*p*q*r
        sigma = S*(p+1)*(q+1)*(r+1)
        d = 2*m-sigma
        assert d > 0
        w, residue = divmod(sigma-M-x,d)
        assert residue or w <= r
print("Offset triples",count,"hits 0")
