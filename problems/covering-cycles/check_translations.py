"""Directly test the translated blocks and missing pairs, including the circular seam."""
from math import gcd

def test(n, q):
    p=n-q-1
    w=[*range(q),2*q,*range(q+1,2*q),*range(2*q+1,p+1)]
    assert len(w)==p
    block=[(x-j*q)%n for j in range(3) for x in w]
    pairs=[frozenset(range(n))-frozenset(block[i:i+n-2]) for i in range(p)]
    assert all(len(pair)==2 for pair in pairs)
    assert pairs[0]=={q,n-1} and pairs[1]=={0,q}
    assert all(pairs[i]=={0,i-1} for i in range(2,q+1))
    assert all(pairs[i]=={0,2*q} for i in range(q+1,2*q+1))
    assert all(pairs[i]=={0,i} for i in range(2*q+1,p))
    assert {min(abs(a-b),n-abs(a-b)) for a,b in pairs}==set(range(1,n//2+1))
    if n<=50:
        y=[(x-j*q)%n for j in range(n) for x in w]
        extended=y+y[:n-3]
        windows={frozenset(extended[i:i+n-2]) for i in range(len(y))}
        assert len(windows)==n*(n-1)//2 and all(len(v)==n-2 for v in windows)

if __name__=='__main__':
    total=0
    for n in range(8,161):
        for q in range(2,n//4+1):
            if gcd(n,q)==1:
                test(n,q)
                total+=1
    print(total,'admissible pairs passed')
