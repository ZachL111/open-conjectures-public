"""Exact checks in the 276-line two-shell obstruction. Python 3.9+.

Only Python standard library is needed. Run with assertions enabled.
The frame and binary coordinates have no real-valued computations.
"""
from itertools import product
from collections import Counter


popcount = getattr(int, "bit_count", lambda x: bin(x).count("1"))


def frame():
    poly = (1,0,1,2,2,2,1)
    G = [(0,)*i + poly + (0,)*(4-i) for i in range(5)]
    W = [tuple(sum(a*b for a,b in zip(u,col))%3 for col in zip(*G))
         for u in product(range(3),repeat=5)]
    assert len(set(W)) == 243
    assert {sum(x!=0 for x in w) for w in W} == {0,6,9}
    def entry(i,j):
        if i < j: return entry(j,i)
        if i == j: return 5
        if i < 243: return 1 if sum(x!=y for x,y in zip(W[i],W[j]))==6 else -1
        a,b = divmod(i-243,3)
        if j < 243: return 1 - 2*(W[j][a]==b)
        return -1 if a == (j-243)//3 else 1
    return [[entry(i,j) for j in range(276)] for i in range(276)]


M = frame()
full = (1<<276)-1
V = [sum(((x<0)^(i>=243)^(j>=243)) << j for j,x in enumerate(row))
     for i,row in enumerate(M)]
assert all(popcount(x)%8==4 for x in V)


def echelon(words):
    D = {}
    for x in words:
        while x:
            i = x.bit_length()-1
            if i not in D:
                D[i] = x
                break
            x ^= D[i]
    return D


R = echelon(V)
assert len(R)==22
I = sorted(R)
Y = [sum(((v>>j)&1)<<k for k,j in enumerate(I)) for v in V]
assert len(set(Y))==276
U = [R[i] for i in I]
for k,j in enumerate(I):
    for s in range(k+1,22):
        if (U[s]>>j)&1:
            U[s] ^= U[k]
assert all(sum(((v>>j)&1)<<k for k,j in enumerate(I))==1<<s for s,v in enumerate(U))
L=[full]+U
assert len(echelon(L))==23
A=[v&w for i,v in enumerate(L) for w in L[i:]]
assert all(popcount((v&w))%2==0 for v in A for w in L)
assert len(echelon(A))==253


def support(w):
    while w:
        b=w&-w
        yield b.bit_length()-1
        w ^= b


def phi(y):
    x=1+2*y
    return sum(x<<(23*i) for i in support(x))


F=[phi(v) for v in Y]
D={}
for i,v in enumerate(F):
    h=1<<i
    while v:
        k=v.bit_length()-1
        if k not in D:
            D[k]=(v,h)
            break
        u,e=D[k]
        v^=u;h^=e
assert len(D)==253


def represent(y):
    v,h=phi(y),0
    while v:
        k=v.bit_length()-1
        if k not in D: return None
        u,e=D[k]
        v^=u;h^=e
    return h


def gray():
    w=0
    for i in range(1<<22):
        if i: w ^= U[(i&-i).bit_length()-1]
        yield i^(i>>1),w


def masks():
    plus=[sum((t>0)<<j for j,t in enumerate(row)) for row in M]
    triples=bytearray(1<<22)
    for y in Y: triples[y]=1
    high=set()
    for i in range(276):
        for j in range(i+1,276):
            a=plus[i]
            b=plus[j]^(full if M[i][j]>0 else 0)
            for k in range(j+1,276):
                y=Y[i]^Y[j]^Y[k]
                if M[i][j]*M[i][k]*M[j][k]>0:
                    assert triples[y] == 0
                    triples[y]=1
                else:
                    c=plus[k]^(full if M[i][k]>0 else 0)
                    h=(full^((a^b)|(a^c)))|(1<<i)|(1<<j)|(1<<k)
                    assert popcount(h)==33
                    high.add(h)
    assert len(high)==128800
    assert triples.count(1)==276+2049300
    print('High blocks',len(high),'singletons and positive triples',triples.count(1),flush=True)
    return triples,high


def check():
    triples,high=masks()
    assert M[0][1]*M[0][2]*M[1][2]==1
    r=represent(Y[0]^Y[1]^Y[2]);assert r is not None
    H0=full^((1<<243)-1);assert H0 in high
    count=0;small=[];w100=0
    for y,v in gray():
        t=popcount(v)
        assert t%4==0 and (t in (0,100,176) or 112<=t<=164)
        if t==100 or t==176:
            w100+=1
            assert popcount(((v if t==100 else v^full)&H0))<=22
        if t%8==4 and not triples[y]:
            z=0;k=0
            for i,w in enumerate(V):
                if popcount((v^w)) in (100,176):
                    k+=1;z^=F[i]
            assert k==23 and z==phi(y)
            count+=1
        z=v^r
        if popcount(z)%4!=1: z^=full
        assert popcount(z)%4==1
        if popcount(z)<93: small.append(z)
    assert count==48600 and w100==11178
    assert len(small)==42 and all(popcount(h)==73 for h in small)
    print('Other quadric points',count,'weight-100 words',w100,'positive-triple supports below 93',len(small),flush=True)
    top=Counter()
    for z in small:
        w=sorted((popcount((z&h)) for h in high),reverse=True)
        top[sum(w[:204])]+=1
    assert top=={4528:42}
    print('Largest 204 intersection total',max(top))


if __name__=='__main__':
    if not __debug__: raise RuntimeError('Enable assertions')
    check()
