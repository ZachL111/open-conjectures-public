"""Independent finite checks for the Boolean subset inequality."""
from itertools import combinations_with_replacement, combinations, product
from math import comb, lcm
from fractions import Fraction
if not __debug__:raise RuntimeError('Run with assertions enabled')


def grid(n):
    m=1<<(n-1)
    count=0
    for v in combinations_with_replacement(range(m),n):
        scores=[0]
        for x in v:scores+=[s+x+1 for s in scores]
        # All points in the half-open box have the same left side.
        # The largest right side is attained just below the upper corner.
        assert sum(v)>=sum((s-1)//m for s in scores[1:]),v
        count+=1
    assert count==comb(m+n-1,n)
    print(f'Dimension {n} checked {count} boxes')


def loss_bound():
    for n in range(2,151):
        for m in range(1,n+1):
            p=n-m
            for h in range(1,n):
                assert m+comb(m,2)+comb(m,3)+p*min(h-1,m)>=m*h
    print('Counting inequality passed through dimension 150')


def obstruction():
    # The p-adic exponent of the factorial ratio in Section 4.
    sets=[S for r in range(1,5) for S in combinations(range(5),r)
          if r<4 or 0 in S]
    degree=[sum(i in S for S in sets) for i in range(5)]
    vector=(27,2,2,2,2)
    assert degree==[15,14,14,14,14]
    def power(n):
        assert 0 <= n < 29**2
        return n//29
    value=sum(power(d*t) for d,t in zip(degree,vector))
    value-=sum(power(sum(vector[i] for i in S)) for S in sets)
    assert value==-1
    print('Five vertices, valuation at 29',value)


def test_matrix(rows):
    col=tuple(map(sum,zip(*rows)))
    assert min(col)>0 and all(sum(r)>0 for r in rows)
    load=[Fraction(0) for d in col]
    for r in rows:
        if sum(r)==1:
            continue
        terms=[Fraction(t,d) for t,d in zip(r,col)]
        denom=lcm(*(t.denominator for t in terms))
        eta=1-sum(terms)+Fraction(1,denom)
        if eta<=0:
            return False
        for j,x in enumerate(r):
            load[j]+=x/eta
    return all(u<=d for u,d in zip(load,col))


def exact(rows):
    col=tuple(map(sum,zip(*rows)))
    den=lcm(*col)
    coeff=[[a*(den//d) for a,d in zip(r,col)] for r in rows]
    for u in product(*(range(d) for d in col)):
        # Maximal floor of each row on the half-open box.
        cost=sum((sum((a+1)*b for a,b in zip(u,r))-1)//den for r in coeff)
        if cost>sum(u):
            return False
    return True


def compare():
    sample=[(1,0)]*3+[(0,1)]*5+[(2,1)]
    assert test_matrix(sample) and exact(sample)
    print('Unequal columns verified')
    for n,entries,limit in ((2,3,5),(3,2,7)):
        pool=[v for v in product(range(entries),repeat=n) if any(v)]
        total=passes=integral=0
        for m in range(1,limit+1):
            for rows in combinations_with_replacement(pool,m):
                if 0 in map(sum,zip(*rows)):
                    continue
                certificate=test_matrix(rows)
                ok=exact(rows)
                assert not certificate or ok,rows
                total+=1
                passes+=certificate
                integral+=ok
        print(n,'columns,',total,'matrices,',passes,'certificates,',integral,'integral')
    for n in range(2,7):
        # Complete graph with two copies of each edge.
        unit=[tuple(int(i==j) for j in range(n)) for i in range(n)]
        rows=unit+[tuple(a+b for a,b in zip(u,v)) for u,v in combinations(unit,2)]*2
        assert test_matrix(rows)
        if n<=4:
            assert exact(rows)
    print('Complete graphs with doubled edges passed')


if __name__=='__main__':
    for j in range(1,6):grid(j)
    loss_bound()
    obstruction()
    compare()
