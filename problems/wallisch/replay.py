"""Alternative enclosure and traversal for the 2/3 classification."""
from collections import Counter
from fractions import Fraction as Q
from math import isqrt,prod
from itertools import count

def prime(n):
    if n%2==0:return n==2
    for f in range(3,isqrt(n)+1,2):
        if n%f==0:return False
    return n>=3

def powindex(q,b):
    return sum(Q(1,q**i) for i in range(b+1))


def lower(p,d,C,i):
    # Q^3i <= p^(2 d 2^i)/C^3. Use leading powers of two
    # and round to the nearest lower power of two.
    u=p**(2*d*2**i) * C.denominator**3
    v=C.numerator**3
    k=(u.bit_length()-v.bit_length()-1)//(3*i)
    if k<=0:return 0
    assert 2**(3*i*k)*v <= u
    return 2**k

def impossible(p,index,d,L,U=None,b=1):
    C=Q(p*(index.numerator+1))
    if U is not None:
        if index*Q(L,L-1)>=1:return False
        C*=Q(U**(b+1),U-1)
        index*=Q(L,L-1)
        first=17 if d==1 and p*L==15 and b>=5 and U==L else L+2
    else:first=L
    p_bound=Q(1)
    for i in range(1,11):
        floor=0
        if U is None:
            floor=lower(p,d,C,i)
        elif p**(2*d*2**i) >= U**3:
            floor=lower(p,d*(b+1),C,i)
        if i>=4 and floor>4:
            if p_bound*(1-Q(2,floor-1))>index:return True
        # use first+2(i-1) without propagating past floor bounds
        m=max(first+2*(i-1),floor)
        p_bound*=Q(m-1,m)
        if p_bound<=index:return False
    raise ArithmeticError('tail')

def crossing(p,x,d):
    k=(2*d-1)//3
    return x*(1-Q(1,p**k))>=1

def timeblock(p,x,d,L,R):
    counts['blocks']+=1
    assert L%2==1 and R%2==1
    if crossing(p,x*powindex(R,1),2*d):return
    if impossible(p,x,d,L,R):return
    if L<R:
        m=((L+R)//2-1)|1
        assert L<=m<R
        yield from timeblock(p,x,d,L,m)
        yield from timeblock(p,x,d,m+2,R)
        return
    if L==p:return
    counts['primality tests']+=1
    if prime(L):
        yield L

def visit(p,seq,x,d,L):
    counts['visits']+=1
    assert x!=1
    if x>1:
        k=next(j for j in count() if x*(1-Q(1,p**(j+1)))>=1)
        assert 3*(k+1)<4*d
        if k and 3*(k+1)>=2*d: survivors.append((p**k*prod(q**e for q,e in seq),p,k,d))
        return
    if (x.numerator+1)**6*p**3 <= p**(4*d):return
    # Double the endpoint until every larger prime is impossible.
    R=L
    while not impossible(p,x,d,R+2):
        R=2*R+1
    for q in timeblock(p,x,d,L,R):
        for b in count(1):
            if impossible(p,x,d,q,q,b):break
            y=x*powindex(q,b)
            if crossing(p,y,d*(b+1)):break
            visit(p,seq+[(q,b)],y,d*(b+1),q+2)

def main():
    for p in range(5,191,2):
        if not prime(p):continue
        x=Q(p,2*p-2)
        for b in count(1):
            if p==5 and impossible(p,x,1,3,3,b):break
            if p>5 and b>10:break
            visit(p,[(3,b)],x*powindex(3,b),b+1,5)
    print('p>=5:',counts)
    counts.clear()
    visit(3,[],Q(3,4),1,5)
    print('p=3:',counts)
    for row in sorted(survivors):print(*row)
    from pathlib import Path
    lines = Path(__file__).with_name("verification.txt").read_text().splitlines()
    expected = [tuple(map(int,line.split()[:4])) for line in lines if line[0].isdigit()]
    assert sorted(survivors) == expected and len(expected) == 15
    print("Cross-check passed.")

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Assertions required.")
    counts=Counter()
    survivors=[]
    main()
